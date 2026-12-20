"""Django adapters for the standalone simulation modules."""

from dataclasses import dataclass

from django import forms

from simulations import comparison, cpu, disk, fragments, pages, routes, subnets

from .tables import Table
from .workshops import (
    AddressPlanForm,
    EditForm,
    SkylineForm,
    TrafficForm,
    TranslationForm,
    WaitForm,
)


class SubnetForm(forms.Form):
    name = "IPv4 subnets"
    hint = "Find host boundaries. A /31 is treated as a point-to-point link. Split into up to 64 child networks."
    cidr = forms.CharField(
        label="IPv4 address / prefix", max_length=32, initial="192.0.2.73/26"
    )
    prefix = forms.IntegerField(
        label="New prefix length (optional)",
        required=False,
        min_value=0,
        max_value=32,
        initial=28,
    )

    def calculate(self):
        address = self.cleaned_data["cidr"]
        prefix = self.cleaned_data["prefix"]
        info = subnets.describe(address)
        self.metrics = {"Usable addresses": info["Usable addresses"]}
        tables = [Table("Address details", ("Property", "Value"), list(info.items()))]
        if prefix is not None:
            children = subnets.split(address, prefix)
            tables.append(
                Table(
                    "Child networks",
                    ("Number", "Network"),
                    list(enumerate(children, 1)),
                )
            )
        return f"{info['Usable addresses']:,} usable addresses", tables


class FragmentForm(forms.Form):
    name = "IPv4 fragments"
    hint = "The total includes the IP header. Each non-final payload must be divisible by eight. Offsets are in units of eight bytes."
    total = forms.IntegerField(
        label="Total bytes", min_value=20, max_value=65535, initial=3000
    )
    mtu = forms.IntegerField(
        label="MTU in bytes", min_value=20, max_value=65535, initial=500
    )
    header = forms.IntegerField(
        label="Header bytes", min_value=20, max_value=60, initial=20
    )
    dont_fragment = forms.BooleanField(label="Set the DF bit", required=False)

    def calculate(self):
        parts = fragments.fragment(**self.cleaned_data)
        self.metrics = {
            "Fragments": len(parts),
            "Bytes on wire": sum(p.size for p in parts),
        }
        table = Table(
            "Fragment trace",
            ("Start byte", "Payload", "Total bytes", "Offset", "MF"),
            [(p.start, p.payload, p.size, p.offset, int(p.more)) for p in parts],
        )
        return (
            f"{len(parts)} packet(s) · {sum(p.payload for p in parts):,} payload bytes",
            [table],
        )


class RoutingForm(forms.Form):
    name = "Route selection"
    hint = "Each row contains a network, a link name and a metric. The longest matching prefix wins. The smaller metric breaks a tie."
    destination = forms.GenericIPAddressField(protocol="IPv4", initial="192.0.2.73")
    table = forms.CharField(
        label="Routes",
        initial=routes.SAMPLE,
        widget=forms.Textarea(attrs={"rows": 6}),
        max_length=4000,
    )

    def calculate(self):
        matched = routes.matching(**self.cleaned_data)
        rows = [(str(r.network), r.link, r.metric) for r in matched]
        self.metrics = {"Matching routes": len(matched)}
        message = f"Forward via {matched[0].link}" if matched else "No matching route"
        return message, [
            Table("Matches in priority order", ("Network", "Link", "Metric"), rows)
        ]


def numbers(text):
    try:
        return [int(v) for v in text.replace(",", " ").split()]
    except ValueError:
        raise ValueError("Separate whole numbers with spaces or commas.") from None


class CPUForm(forms.Form):
    name = "CPU scheduling"
    hint = "Enter one process per line as name, arrival and burst, separated by spaces. A quantum only affects round robin."
    jobs = forms.CharField(
        widget=forms.Textarea(attrs={"rows": 5}), max_length=1700, initial=cpu.SAMPLE
    )
    policy = forms.ChoiceField(choices=cpu.POLICIES, initial="rr")
    quantum = forms.IntegerField(min_value=1, max_value=5000, initial=2)

    def calculate(self):
        data = self.cleaned_data
        jobs = cpu.parse(data["jobs"])
        trace, stats = cpu.schedule(jobs, data["policy"], data["quantum"])
        alternatives = comparison.processors(jobs, data["quantum"])
        wait = sum(r.waiting for r in stats) / len(stats)
        self.metrics = {
            "Mean waiting time (ticks)": wait,
            "Mean response time (ticks)": sum(r.response for r in stats) / len(stats),
        }
        return f"Mean waiting time · {wait:.2f} ticks", [
            Table(
                "Compare CPU policies",
                ("Policy", "Wait", "Turnaround", "Response"),
                [
                    (
                        row.policy,
                        f"{row.waiting:.2f}",
                        f"{row.turnaround:.2f}",
                        f"{row.response:.2f}",
                    )
                    for row in alternatives
                ],
                data["policy"].upper(),
                "Mean times in ticks. A shorter wait can come with a slower first response.",
            ),
            Table(
                "Per process",
                ("ID", "Finish", "Turnaround", "Waiting", "Response"),
                stats,
            ),
            Table("Execution order", ("Process", "Start", "End"), trace),
        ]


class PageForm(forms.Form):
    name = "Page replacement"
    hint = "Enter the page sequence in order. Compare FIFO with 3 and 4 frames. Optimal uses the entire future sequence."
    sequence = forms.CharField(
        max_length=4000, initial=pages.SAMPLE, widget=forms.Textarea(attrs={"rows": 3})
    )
    capacity = forms.IntegerField(label="Frames", min_value=1, max_value=32, initial=3)
    policy = forms.ChoiceField(choices=pages.POLICIES, initial="fifo")

    def calculate(self):
        data = self.cleaned_data
        sequence = numbers(data["sequence"])
        trace = pages.simulate(sequence, data["capacity"], data["policy"])
        alternatives = comparison.memory(sequence, data["capacity"])
        hits = sum(s.hit for s in trace)
        rows = [
            (
                s.page,
                " · ".join(map(str, s.frames)),
                "Hit" if s.hit else "Fault",
                s.evicted if s.evicted is not None else "—",
            )
            for s in trace
        ]
        self.metrics = {"Page faults": len(trace) - hits, "Hits": hits}
        return f"{len(trace) - hits} faults · {hits} hits", [
            Table(
                "Compare replacement policies",
                ("Policy", "Faults", "Hits", "Hit rate"),
                [
                    (r.policy, r.faults, r.hits, f"{r.hit_percent:.1f}%")
                    for r in alternatives
                ],
                data["policy"].upper(),
                "OPT uses future requests as a lower bound on page faults.",
            ),
            Table(
                "Memory after each request",
                ("Page", "Frames", "Result", "Evicted"),
                rows,
            ),
        ]


class DiskForm(forms.Form):
    name = "Disk scheduling"
    hint = "Requests are cylinder numbers starting at zero. Both end-to-end wraps and travel to the disk boundary count as movement."
    requests = forms.CharField(
        max_length=3000, initial=disk.SAMPLE, widget=forms.Textarea(attrs={"rows": 3})
    )
    head = forms.IntegerField(label="Starting cylinder", min_value=0, initial=53)
    cylinders = forms.IntegerField(min_value=1, max_value=100000, initial=200)
    direction = forms.ChoiceField(
        choices=[("up", "Higher first"), ("down", "Lower first")], initial="up"
    )
    policy = forms.ChoiceField(choices=disk.POLICIES, initial="scan")

    def calculate(self):
        data = self.cleaned_data.copy()
        data["requests"] = numbers(data["requests"])
        trace = disk.schedule(**data)
        selected = data.pop("policy")
        alternatives = comparison.drives(**data)
        self.metrics = {"Head travel (cylinders)": sum(m.distance for m in trace)}
        return f"Total movement · {sum(m.distance for m in trace)} cylinders", [
            Table(
                "Compare disk policies",
                ("Policy", "Total distance", "Longest move"),
                alternatives,
                selected.upper(),
                "Distances are in cylinders. FCFS and SSTF ignore the initial sweep direction.",
            ),
            Table("Head movement", ("From", "To", "Reason", "Distance"), trace),
        ]


GROUPS = (
    (
        "Networking",
        {
            "subnets": SubnetForm,
            "fragments": FragmentForm,
            "routes": RoutingForm,
            "vlsm": AddressPlanForm,
            "bucket": TrafficForm,
        },
    ),
    (
        "Operating systems",
        {
            "cpu": CPUForm,
            "pages": PageForm,
            "disk": DiskForm,
            "tlb": TranslationForm,
            "waits": WaitForm,
        },
    ),
    ("Algorithms", {"edits": EditForm, "skyline": SkylineForm}),
)
TOOLS = {key: form for _, tools in GROUPS for key, form in tools.items()}


@dataclass(frozen=True)
class Experiment:
    slug: str
    form: forms.Form
    summary: str
    tables: list[Table]

    @property
    def metrics(self):
        return self.form.metrics if self.summary else {}

    @property
    def inputs(self):
        """Store only declared fields, preserving the distinction between zero and blank."""
        if self.form.errors:
            raise ValueError("Correct the form before saving an experiment.")
        return {
            key: "" if value is None else str(value)
            for key, value in self.form.cleaned_data.items()
        }


def evaluate(slug, data=None):
    form_type = TOOLS[slug]
    if data is None:
        data = {
            k: f.initial
            for k, f in form_type.base_fields.items()
            if f.initial is not None
        }
    form = form_type(data)
    summary, tables = "", []
    if form.is_valid():
        try:
            summary, tables = form.calculate()
        except ValueError as exc:
            form.add_error(None, str(exc))
    return Experiment(slug, form, summary, tables)
