import csv
from datetime import UTC

from django import forms
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.http import Http404, HttpResponse, HttpResponseBadRequest
from django.shortcuts import redirect, render
from django.urls import reverse
from django.views.decorators.http import (
    require_http_methods,
    require_POST,
    require_safe,
)

from .catalog import TRACKS, resolve
from .models import Progress, grade
from .study import Workbook


class EntryForm(forms.Form):
    answer = forms.CharField(
        max_length=13,
        label="Your answer",
        widget=forms.TextInput(
            attrs={"autocomplete": "off", "placeholder": "Enter a whole number"}
        ),
    )
    version = forms.IntegerField(
        min_value=0, max_value=2147483647, widget=forms.HiddenInput
    )

    def __init__(self, question, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.question = question

    def clean_answer(self):
        value = self.cleaned_data["answer"]
        try:
            self.question.check(value)
        except ValueError as exc:
            raise forms.ValidationError(str(exc)) from exc
        return value


def exercise_or_404(key):
    try:
        return resolve(key)
    except KeyError:
        raise Http404 from None


@login_required
@require_safe
def index(request):
    book = Workbook(request.user)
    return render(
        request,
        "practice/index.html",
        {
            "stats": book.summary(),
            "tracks": list(book.cards()),
            "suggestion": book.recommend(),
        },
    )


@login_required
@require_http_methods(["GET", "POST"])
def solve(request, key):
    item = exercise_or_404(key)
    question = item.question
    book = Workbook(request.user)
    row = book.rows.get(key)
    version = row.attempts if row else 0
    form = EntryForm(
        question,
        request.POST if request.method == "POST" else None,
        initial={"version": version},
    )
    if request.method == "POST" and form.is_valid():
        data = form.cleaned_data
        if not grade(request.user, key, data["answer"], data["version"]):
            messages.info(
                request, "This answer form is out of date. Your score is unchanged."
            )
            return redirect("practice:solve", key=key)
        return redirect(reverse("practice:solve", args=[key]) + "?result=1")
    feedback = (
        request.method == "GET" and version > 0 and request.GET.get("result") == "1"
    )
    suggestion = next(
        (q for q in book.select(item.track.key, "new") if q.key != key), None
    )
    return render(
        request,
        "practice/solve.html",
        {
            "item": item,
            "question": question,
            "form": form,
            "progress": row,
            "feedback": feedback,
            "suggestion": suggestion,
            "stats": book.summary(item.track.key),
        },
    )


class SearchForm(forms.Form):
    track = forms.ChoiceField(
        choices=[("", "All subjects")] + [(t.key, t.title) for t in TRACKS],
        required=False,
        label="Subject",
    )
    mode = forms.ChoiceField(
        choices=[
            ("", "Any status"),
            ("new", "New"),
            ("retry", "To retry"),
            ("solved", "Solved"),
            ("saved", "Saved"),
        ],
        required=False,
        label="Progress",
    )
    q = forms.CharField(
        required=False,
        max_length=64,
        label="Concept or exercise ID",
        widget=forms.TextInput(
            attrs={"type": "search", "placeholder": "Try subnet or slicing-01"}
        ),
    )


@login_required
@require_safe
def browse(request):
    book = Workbook(request.user)
    form = SearchForm(request.GET)
    items = []
    if form.is_valid():
        search = form.cleaned_data["q"].casefold()
        for item in book.select(
            form.cleaned_data["track"] or None, form.cleaned_data["mode"] or "all"
        ):
            if (
                search
                and search
                not in f"{item.key} {item.skill.name} {item.track.title}".casefold()
            ):
                continue
            items.append((item, book.status(item)))
    page = Paginator(items, 15).get_page(request.GET.get("page"))
    return render(request, "practice/browse.html", {"form": form, "page": page})


@login_required
@require_POST
def bookmark(request, key):
    exercise_or_404(key)
    value = request.POST.get("saved")
    if value not in ("0", "1"):
        return HttpResponseBadRequest("Use 0 or 1 for saved.")
    if value == "1":
        Progress.objects.update_or_create(
            owner=request.user, key=key, defaults={"saved": True}
        )
        messages.success(request, "Added to your saved questions.")
    else:
        Progress.objects.filter(owner=request.user, key=key).update(saved=False)
        messages.success(request, "Removed from your saved questions.")
    suffix = "?result=1" if request.POST.get("result") == "1" else ""
    return redirect(reverse("practice:solve", args=[key]) + suffix)


@login_required
@require_safe
def export_progress(request):
    book = Workbook(request.user)
    response = HttpResponse(
        content_type="text/csv; charset=utf-8",
        headers={
            "Content-Disposition": 'attachment; filename="practice-progress.csv"',
            "Cache-Control": "private, no-store",
        },
    )
    writer = csv.writer(response)
    writer.writerow(
        [
            "Question",
            "Subject",
            "Concept",
            "State",
            "Saved",
            "Attempts",
            "Correct",
            "Last answer (UTC)",
        ]
    )
    for item in book.pool:
        row = book.rows.get(item.key)
        if not row or not (row.attempts or row.saved):
            continue
        writer.writerow(
            [
                item.key,
                item.track.title,
                item.skill.name,
                row.status,
                "yes" if row.saved else "no",
                row.attempts,
                row.correct,
                row.answered_at.astimezone(UTC).isoformat(timespec="seconds")
                if row.answered_at
                else "",
            ]
        )
    return response
