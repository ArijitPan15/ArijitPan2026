from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.views.decorators.http import require_http_methods, require_POST

from .forms import ApplicationForm
from .models import Application


@login_required
@require_http_methods(["GET", "POST"])
def index(request, pk=None):
    jobs = Application.objects.filter(owner=request.user)
    current = get_object_or_404(jobs, pk=pk) if pk is not None else None
    form = ApplicationForm(
        request.POST if request.method == "POST" else None, instance=current
    )
    if request.method == "POST" and form.is_valid():
        job = form.save(commit=False)
        job.owner = request.user
        job.save()
        messages.success(request, f"Saved {job}.")
        return redirect("applications:index")

    query = request.GET.get("q", "").strip()[:100]
    stage = request.GET.get("stage")
    if query:
        jobs = jobs.filter(Q(company__icontains=query) | Q(role__icontains=query))
    if stage in Application.Stage.values:
        jobs = jobs.filter(stage=stage)
    return render(
        request,
        "applications.html",
        {
            "form": form,
            "jobs": jobs,
            "editing": current,
            "q": query,
            "stages": Application.Stage.choices,
            "stage": stage,
            "today": timezone.localdate(),
        },
    )


@login_required
@require_POST
def remove(request, pk):
    get_object_or_404(Application, owner=request.user, pk=pk).delete()
    messages.success(request, "Application removed.")
    return redirect("applications:index")
