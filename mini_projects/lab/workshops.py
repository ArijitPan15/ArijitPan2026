"""Present the networking, OS and DSA workshop traces as accessible tables."""

from django import forms

from simulations import bucket, edits, skyline, tlb, vlsm, waits

from .tables import Table


def text_box(label, sample, rows=5):
    return forms.CharField(
        label=label,
        initial=sample,
        widget=forms.Textarea(attrs={"rows": rows}),
        max_length=3600,
    )


class AddressPlanForm(forms.Form):
    name = "Subnet planning"
    hint = "Enter one LAN name and host count per line. Each LAN reserves its network and broadcast addresses."
    parent = forms.CharField(
        label="Parent IPv4 network", initial="192.0.2.0/24", max_length=32
    )
    requests = text_box("LANs and host counts", vlsm.SAMPLE)

    def calculate(self):
        blocks, free = vlsm.plan(**self.cleaned_data)
        left = sum(n.num_addresses for n in free)
        self.metrics = {
            "Unassigned addresses": left,
            "Spare hosts": sum(row.spare for row in blocks),
        }
        return f"{len(blocks)} LANs · {left:,} unassigned addresses", [
            Table(
                "Address plan",
                ("LAN", "Hosts", "Network", "First host", "Last host", "Spare hosts"),
                [
                    (
                        row.name,
                        row.requested,
                        str(row.network),
                        str(row.first),
                        str(row.last),
                        row.spare,
                    )
                    for row in blocks
                ],
                caption="Largest blocks come first. Spare hosts are already inside a LAN.",
            ),
            Table(
                "Unassigned ranges",
                ("Network", "Addresses"),
                [(str(n), n.num_addresses) for n in free] or [("Fully allocated", 0)],
            ),
        ]


class TrafficForm(forms.Form):
    name = "Token bucket"
    hint = "The bucket starts full. Enter time in milliseconds and size in bytes. A dropped packet consumes no tokens."
    capacity = forms.IntegerField(
        label="Burst capacity in bytes", min_value=1, max_value=10**9, initial=1000
    )
    rate = forms.IntegerField(
        label="Refill in bytes per second", min_value=1, max_value=10**9, initial=400
    )
    packets = text_box("Packet arrivals", bucket.SAMPLE, 7)

    def calculate(self):
        rows = bucket.trace(**self.cleaned_data)
        passed = [r.size for r in rows if r.result == "Pass"]
        self.metrics = {
            "Admitted packets": len(passed),
            "Admitted bytes": sum(passed),
            "Dropped packets": len(rows) - len(passed),
        }
        return (
            f"{len(passed)} of {len(rows)} passed · {sum(passed):,} bytes admitted",
            [
                Table(
                    "Refill and admission",
                    ("Time (ms)", "Bytes", "Before", "After", "Result"),
                    [
                        (
                            r.time_ms,
                            r.size,
                            bucket.balance(r.before),
                            bucket.balance(r.after),
                            r.result,
                        )
                        for r in rows
                    ],
                    caption="Before and after show available bytes. Oversize packets can never fit, even after a full refill.",
                )
            ],
        )


class TranslationForm(forms.Form):
    name = "Address translation"
    hint = "List physical frames in virtual page order, starting at page zero. A dash marks an absent page. Faults leave the page table unchanged."
    table = text_box("Page table", tlb.SAMPLE_TABLE, 2)
    addresses = text_box("Virtual byte addresses", tlb.SAMPLE_ADDRESSES, 3)
    page_size = forms.IntegerField(
        label="Page size in bytes", min_value=1, max_value=2**20, initial=1024
    )
    capacity = forms.IntegerField(
        label="TLB entries", min_value=0, max_value=32, initial=2
    )

    def calculate(self):
        rows = tlb.translate(**self.cleaned_data)
        hits = sum(r.source == "TLB hit" for r in rows)
        faults = sum(r.source == "Page fault" for r in rows)
        self.metrics = {"TLB hits": hits, "Page faults": faults}
        return f"{hits} TLB hits · {faults} page faults · {len(rows)} addresses", [
            Table(
                "Translation trace",
                ("Virtual", "Page", "Offset", "Source", "Physical", "Evicted", "TLB"),
                [
                    (
                        r.address,
                        r.page,
                        r.offset,
                        r.source,
                        r.physical if r.physical is not None else "—",
                        r.evicted if r.evicted is not None else "—",
                        ", ".join(map(str, r.cache)) or "—",
                    )
                    for r in rows
                ],
                caption="The translation lookaside buffer (TLB) lists pages from least to most recently used. Physical address equals frame × page size + offset.",
            )
        ]


class WaitForm(forms.Form):
    name = "Deadlock detection"
    hint = "Write one waiting process and one owner per line. Every lock has one owner. A dash in the second column marks a runnable process."
    edges = text_box("Wait relations", waits.SAMPLE, 7)

    def calculate(self):
        report = waits.analyse(**self.cleaned_data)
        stuck = sum(map(len, report.cycles))
        self.metrics = {"Cycles": len(report.cycles), "Deadlocked processes": stuck}
        return f"{len(report.cycles)} cycles · {stuck} deadlocked processes", [
            Table(
                "Wait cycles",
                ("Chain",),
                [(" → ".join((*cycle, cycle[0])),) for cycle in report.cycles]
                or [("No cycle",)],
            ),
            Table(
                "Process states",
                ("Process", "Waits for", "State", "Chain ends at"),
                list(report.rows),
                caption="A worker waiting on a cycle cannot advance, even though it is outside that cycle.",
            ),
        ]


class EditForm(forms.Form):
    name = "Edit distance"
    hint = "Transform one string into another. Insert, delete or replace one character at a time. Leading and trailing spaces count."
    source = forms.CharField(
        max_length=64, required=False, strip=False, initial="kitten"
    )
    target = forms.CharField(
        max_length=64, required=False, strip=False, initial="sitting"
    )

    def calculate(self):
        solution = edits.solve(**self.cleaned_data)
        self.solution = solution
        self.metrics = {"Edits": solution.cost}
        return f"Minimum edits · {solution.cost}", [
            Table(
                "One shortest edit script",
                ("Action", "Index", "Before", "After", "Result"),
                [
                    (r.action, r.index, repr(r.old), repr(r.new), repr(r.result))
                    for r in solution.changes
                ]
                or [("No changes", "—", "—", "—", repr(self.cleaned_data["source"]))],
                caption="Each index starts at zero and refers to the string after the previous change.",
            )
        ]


class SkylineForm(forms.Form):
    name = "Largest rectangle"
    hint = "Enter non-negative heights separated by spaces or commas. Every bar has width one. Equal areas favour the leftmost, then widest span."
    heights = text_box("Bar heights", skyline.SAMPLE, 3)

    def calculate(self):
        try:
            self.bars = [
                int(n) for n in self.cleaned_data["heights"].replace(",", " ").split()
            ]
        except ValueError:
            raise ValueError("Use whole numbers for every height.") from None
        self.best, steps = skyline.analyse(self.bars)
        self.metrics = {
            "Area": self.best.area,
            "Width": self.best.stop - self.best.start,
            "Height": self.best.height,
        }
        return f"Largest area · {self.best.area:,} square units", [
            Table(
                "Stack removals",
                ("Boundary", "First bar", "Width", "Height", "Area", "Best so far"),
                [
                    (
                        e.boundary,
                        e.candidate.start,
                        e.candidate.stop - e.candidate.start,
                        e.candidate.height,
                        e.candidate.area,
                        e.best.area,
                    )
                    for e in steps
                ]
                or [("—", "—", 0, 0, 0, 0)],
                caption="Bars are numbered from zero. A shorter bar closes a candidate. A final zero closes the remaining spans.",
            )
        ]
