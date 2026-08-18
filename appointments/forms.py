from datetime import date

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
            "appointment_date": forms.DateInput(attrs={"type": "date"}),
            "appointment_time": forms.TimeInput(attrs={"type": "time"}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["barber"].queryset = Barber.objects.filter(is_available=True)
        self.fields["service"].queryset = Service.objects.filter(is_available=True)

    def clean_appointment_date(self):
        appointment_date = self.cleaned_data["appointment_date"]

        if appointment_date < date.today():
            raise forms.ValidationError("Please choose today or a future date.")

        return appointment_date