"""Render simulations from the same validated input as a saved run."""

from django.http import Http404
from django.shortcuts import render
from django.views.decorators.http import require_safe

from . import diagrams
from .catalog import GROUPS, TOOLS, evaluate
from .forms import SaveForm


def render_run(request, run, **extra):
    if run.summary and run.slug == "edits":
        extra["matrix"] = diagrams.matrix(run.form)
    if run.summary and run.slug == "skyline":
        extra["skyline"] = diagrams.skyline(run.form)
    return render(
        request,
        "lab.html",
        {
            "slug": run.slug,
            "form": run.form,
            "summary": run.summary,
            "inputs": run.inputs if run.summary else {},
            "save_form": SaveForm(),
            "tables": run.tables,
            "groups": [
                (group, [(key, f.name) for key, f in tools.items()])
                for group, tools in GROUPS
            ],
            **extra,
        },
    )


@require_safe
def run(request, slug="subnets"):
    if slug not in TOOLS:
        raise Http404
    return render_run(request, evaluate(slug, request.GET or None))
