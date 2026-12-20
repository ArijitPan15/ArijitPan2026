from datetime import timedelta

from django import forms
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import IntegrityError, transaction
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.utils import timezone
from django.views.decorators.http import require_http_methods, require_POST

from .models import HOURS, Reservation


class DayForm(forms.Form):
    day = forms.DateField(
        widget=forms.DateInput(format="%Y-%m-%d", attrs={"type": "date"})
    )

    def clean_day(self):
        day = self.cleaned_data["day"]
        if not timezone.localdate() <= day <= timezone.localdate() + timedelta(days=13):
            raise forms.ValidationError("Choose today or one of the next 13 days.")
        return day


class BookingForm(DayForm):
    room = forms.ChoiceField(choices=Reservation.Room.choices)
    hour = forms.TypedChoiceField(choices=HOURS, coerce=int)

    def clean(self):
        data = super().clean()
        now = timezone.localtime()
        if data.get("day") == now.date() and data.get("hour", 24) <= now.hour:
            raise forms.ValidationError("That hour has started. Select a later slot.")
        return data


@login_required
@require_http_methods(["GET", "POST"])
def index(request):
    now = timezone.localtime()
    today = now.date()
    if request.method == "POST":
        booking = BookingForm(request.POST)
        if booking.is_valid():
            try:
                with transaction.atomic():
                    Reservation.objects.create(
                        owner=request.user, **booking.cleaned_data
                    )
            except IntegrityError:
                messages.error(
                    request,
                    "This room or your own schedule is already booked for that hour.",
                )
            else:
                messages.success(request, "Room reserved.")
            return redirect(
                f"{reverse('rooms:index')}?day={booking.cleaned_data['day']}"
            )
        messages.error(
            request, "Choose an available future hour within the next 14 days."
        )
    day_form = DayForm(request.GET or None, initial={"day": today})
    day = day_form.cleaned_data["day"] if day_form.is_valid() else today
    taken = {
        (slot.room, slot.hour): slot.owner_id
        for slot in Reservation.objects.filter(day=day)
    }
    rows = []
    for hour, time_label in HOURS:
        slots = []
        for room, label in Reservation.Room.choices:
            owner = taken.get((room, hour))
            if day == today and hour <= now.hour:
                status = "Ended" if hour < now.hour else "Started"
            elif owner:
                status = "Yours" if owner == request.user.pk else "Taken"
            elif any(
                taken.get((r, hour)) == request.user.pk for r in Reservation.Room.values
            ):
                status = "Busy"
            else:
                status = "Free"
            slots.append((room, label, status))
        rows.append((hour, time_label, slots))
    mine = Reservation.objects.filter(owner=request.user).filter(
        Q(day__gt=today) | Q(day=today, hour__gt=now.hour)
    )
    return render(
        request,
        "rooms.html",
        {
            "form": day_form,
            "day": day,
            "rows": rows,
            "mine": mine,
            "rooms": Reservation.Room.labels,
        },
    )


@login_required
@require_POST
def cancel(request, pk):
    slot = get_object_or_404(Reservation, owner=request.user, pk=pk)
    now = timezone.localtime()
    if (slot.day, slot.hour) <= (now.date(), now.hour):
        messages.error(request, "Only upcoming reservations can be cancelled.")
    else:
        slot.delete()
        messages.success(request, "Reservation cancelled.")
    return redirect("rooms:index")
