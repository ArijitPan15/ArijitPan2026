from django import forms


class SaveForm(forms.Form):
    title = forms.CharField(max_length=80, label="Run title")
    notes = forms.CharField(
        max_length=600,
        required=False,
        label="Observation (optional)",
        widget=forms.Textarea(attrs={"rows": 3}),
    )
