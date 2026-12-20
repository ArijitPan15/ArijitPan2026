"""Django adapters for the standalone simulation modules."""

from dataclasses import dataclass

from django import forms
from django.http import Http404
from django.shortcuts import render
from django.views.decorators.http import require_safe

from simulations import fragments, routes, subnets


@dataclass(frozen=True)
class Table:
    title: str
    columns: tuple
    rows: list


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
        message = f"Forward via {matched[0].link}" if matched else "No matching route"
        return message, [
            Table("Matches in priority order", ("Network", "Link", "Metric"), rows)
        ]


TOOLS = {"subnets": SubnetForm, "fragments": FragmentForm, "routes": RoutingForm}


@require_safe
def run(request, slug="subnets"):
    if slug not in TOOLS:
        raise Http404
    form_type = TOOLS[slug]
    defaults = {
        key: field.initial
        for key, field in form_type.base_fields.items()
        if field.initial is not None
    }
    form = form_type(request.GET or defaults)
    summary, tables = "", []
    if form.is_valid():
        try:
            summary, tables = form.calculate()
        except ValueError as exc:
            form.add_error(None, str(exc))
    return render(
        request,
        "lab.html",
        {
            "form": form,
            "slug": slug,
            "tools": [(key, f.name) for key, f in TOOLS.items()],
            "summary": summary,
            "tables": tables,
        },
    )
