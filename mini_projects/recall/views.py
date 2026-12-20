from django import forms
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseBadRequest
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.views.decorators.http import require_http_methods, require_POST

from .models import Card


class NewCard(forms.ModelForm):
    class Meta:
        model = Card
        fields = ["topic", "question", "answer"]
        widgets = {"answer": forms.Textarea(attrs={"rows": 4})}


@login_required
@require_http_methods(["GET", "POST"])
def index(request):
    form = NewCard(request.POST if request.method == "POST" else None)
    if request.method == "POST" and form.is_valid():
        card = form.save(commit=False)
        card.owner = request.user
        card.save()
        messages.success(request, "Card ready to review.")
        return redirect("recall:index")
    cards = Card.objects.filter(owner=request.user)
    today = timezone.localdate()
    due = cards.filter(due__lte=today)
    return render(
        request,
        "recall.html",
        {"form": form, "card": due.first(), "due_count": due.count(), "cards": cards},
    )


@login_required
@require_POST
def review(request, pk):
    card = get_object_or_404(Card, owner=request.user, pk=pk)
    try:
        updated = card.grade(request.POST.get("grade"), timezone.localdate())
    except ValueError:
        return HttpResponseBadRequest("Choose a grade.")
    if updated:
        card.refresh_from_db()
        messages.success(request, f"Next review on {card.due:%d %b %Y}.")
    else:
        messages.info(request, "That card is already scheduled.")
    return redirect("recall:index")


@login_required
@require_POST
def remove(request, pk):
    get_object_or_404(Card, owner=request.user, pk=pk).delete()
    return redirect("recall:index")
