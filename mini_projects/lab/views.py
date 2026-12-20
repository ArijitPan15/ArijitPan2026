"""Render simulations from the same validated input as a saved run."""

from django.http import Http404
from django.shortcuts import render
from django.views.decorators.http import require_safe

from .catalog import GROUPS, TOOLS, evaluate


def render_run(request, run, **extra):
    return render(
        request,
        "lab.html",
        {
            "slug": run.slug,
            "form": run.form,
            "summary": run.summary,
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
