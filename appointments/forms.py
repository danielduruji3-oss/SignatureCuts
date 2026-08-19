from django import forms
from .models import Appointment, Barber, Service


class AppointmentForm(forms.ModelForm):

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
                "placeholder": "Enter your name",
            }),

            "customer_phone": forms.TextInput(attrs={
                "placeholder": "Enter your phone number",
                "type": "tel",
            }),

            "barber": forms.Select(attrs={
                "class": "form-control",
            }),

            "service": forms.Select(attrs={
                "class": "form-control",
            }),

            "appointment_date": forms.DateInput(attrs={
                "type": "date",
                "class": "form-control",
            }),

            "appointment_time": forms.TimeInput(attrs={
                "type": "time",
                "class": "form-control",
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields["barber"].queryset = Barber.objects.filter(
            is_available=True
        )

        self.fields["service"].queryset = Service.objects.filter(
            is_available=True
        )