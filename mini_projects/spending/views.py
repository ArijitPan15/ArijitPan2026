import csv
import re
from collections import defaultdict
from datetime import date
from decimal import Decimal

from django import forms
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse, HttpResponseBadRequest
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.utils import timezone
from django.views.decorators.http import (
    require_http_methods,
    require_POST,
    require_safe,
)

from .models import Expense


class ExpenseForm(forms.ModelForm):
    class Meta:
        model = Expense
        fields = ["item", "amount", "category", "day"]
        widgets = {"day": forms.DateInput(format="%Y-%m-%d", attrs={"type": "date"})}

    def clean_day(self):
        day = self.cleaned_data["day"]
        if day.year < 1000 or day > timezone.localdate():
            raise forms.ValidationError("Choose a valid past date or today.")
        return day


def records(request):
    month = request.GET.get("month") or timezone.localdate().strftime("%Y-%m")
    if not re.fullmatch(r"[1-9][0-9]{3}-(0[1-9]|1[0-2])", month):
        raise ValueError
    start = date.fromisoformat(month + "-01")
    return month, Expense.objects.filter(
        owner=request.user, day__year=start.year, day__month=start.month
    )


def back(day):
    return redirect(f"{reverse('spending:index')}?month={day:%Y-%m}")


@login_required
@require_http_methods(["GET", "POST"])
def index(request):
    try:
        month, expenses = records(request)
    except ValueError:
        return HttpResponseBadRequest("Expected a month in YYYY-MM format.")
    form = ExpenseForm(request.POST if request.method == "POST" else None)
    if request.method == "POST" and form.is_valid():
        expense = form.save(commit=False)
        expense.owner = request.user
        expense.save()
        messages.success(request, "Expense added.")
        return back(expense.day)
    # Sum as Decimals in Python to avoid SQLite floating point aggregation.
    totals = defaultdict(Decimal)
    for expense in expenses:
        totals[expense.get_category_display()] += expense.amount
    return render(
        request,
        "spending.html",
        {
            "form": form,
            "month": month,
            "expenses": expenses,
            "categories": sorted(totals.items()),
            "total": sum(totals.values(), Decimal(0)),
        },
    )


@login_required
@require_POST
def remove(request, pk):
    item = get_object_or_404(Expense, owner=request.user, pk=pk)
    item.delete()
    return back(item.day)


@login_required
@require_safe
def statement(request):
    try:
        month, expenses = records(request)
    except ValueError:
        return HttpResponseBadRequest("Expected a month in YYYY-MM format.")
    response = HttpResponse(content_type="text/csv; charset=utf-8")
    response["Content-Disposition"] = f'attachment; filename="expenses-{month}.csv"'
    writer = csv.writer(response)
    writer.writerow(["Date", "Item", "Category", "INR"])
    for expense in expenses.iterator():
        item = expense.item
        if item.lstrip().startswith(("=", "+", "-", "@")):
            item = "'" + item
        writer.writerow(
            [
                expense.day.isoformat(),
                item,
                expense.get_category_display(),
                f"{expense.amount:.2f}",
            ]
        )
    return response
