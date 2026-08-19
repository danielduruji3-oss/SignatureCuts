from django import forms
from .models import Appointment, Barber, Service


class AppointmentForm(forms.ModelForm):

    barber = forms.ModelChoiceField(
        queryset=Barber.objects.filter(is_available=True),
        empty_label="- Select a barber -",
        widget=forms.Select(attrs={
            "class": "form-control",
        }),
    )

    service = forms.ModelChoiceField(
        queryset=Service.objects.filter(is_available=True),
        empty_label="- Select a service -",
        widget=forms.Select(attrs={
            "class": "form-control",
        }),
    )

    class Meta:
        model = Appointment
        fields = [
            "customer_name",
            "customer_phone",
            "barber",
            "service",
            "appointment_date",
            "appointment_time",
        ]

        widgets = {
            "customer_name": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Enter your full name",
            }),

            "customer_phone": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Enter your phone number",
                "type": "tel",
            }),

            "appointment_date": forms.DateInput(attrs={
                "class": "form-control",
                "type": "date",
            }),

            "appointment_time": forms.TimeInput(attrs={
                "class": "form-control",
                "type": "time",
            }),
        }