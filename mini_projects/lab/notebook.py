"""Private lab notebook views. Only simulation inputs come from a browser."""

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.exceptions import ValidationError
from django.core.paginator import Paginator
from django.http import Http404
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.cache import never_cache
from django.views.decorators.http import require_POST, require_safe

from .catalog import TOOLS, evaluate
from .forms import SaveForm
from .models import Entry
from .views import render_run


def owned(user, pk):
    return get_object_or_404(Entry.objects.for_user(user), pk=pk)


@never_cache
@login_required
@require_safe
def index(request):
    entries = Entry.objects.for_user(request.user)
    page = Paginator(entries, 10).get_page(request.GET.get("page"))
    return render(request, "lab/notebook.html", {"page": page})


@never_cache
@login_required
@require_POST
def save(request, slug):
    if slug not in TOOLS:
        raise Http404
    run = evaluate(slug, request.POST)
    form = SaveForm(request.POST)
    if form.is_valid() and run.summary:
        try:
            entry = Entry.record(request.user, run, **form.cleaned_data)
        except ValidationError as exc:
            form.add_error(None, exc)
        else:
            messages.success(request, "Saved to your lab notebook.")
            return redirect("lab:replay", pk=entry.pk)
    return render_run(request, run, save_form=form)


@never_cache
@login_required
@require_safe
def replay(request, pk):
    entry = owned(request.user, pk)
    try:
        experiment = entry.replay()
    except ValidationError as exc:
        raise Http404 from exc
    return render_run(request, experiment, entry=entry)


@never_cache
@login_required
@require_POST
def delete(request, pk):
    entry = owned(request.user, pk)
    entry.delete()
    messages.success(request, "Removed the saved run.")
    return redirect("lab:notebook")
