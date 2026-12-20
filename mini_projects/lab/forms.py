from django import forms
from django.db.models import Q

from .catalog import TOOLS


class SaveForm(forms.Form):
    title = forms.CharField(max_length=80, label="Run title")
    notes = forms.CharField(
        max_length=600,
        required=False,
        label="Observation (optional)",
        widget=forms.Textarea(attrs={"rows": 3}),
    )


class SearchForm(forms.Form):
    tool = forms.ChoiceField(
        label="Simulator",
        required=False,
        choices=[("", "All simulators")]
        + [(key, form.name) for key, form in TOOLS.items()],
    )
    q = forms.CharField(
        label="Title or note",
        max_length=80,
        required=False,
        widget=forms.TextInput(attrs={"type": "search"}),
    )

    def results(self, entries):
        if not self.is_valid():
            return entries.none()
        tool = self.cleaned_data["tool"]
        text = self.cleaned_data["q"]
        if tool:
            entries = entries.filter(tool=tool)
        if text:
            entries = entries.filter(
                Q(title__icontains=text) | Q(notes__icontains=text)
            )
        return entries
