from django.shortcuts import render
from .forms import AppointmentForm


def home(request):
    return render(request, "home.html")


def book_appointment(request):

    if request.method == "POST":

        form = AppointmentForm(request.POST)

        if form.is_valid():

            appointment = form.save()

            return render(
                request,
                "book_appointment.html",
                {
                    "form": AppointmentForm(),
                    "success": True,
                    "appointment": appointment,
                }
            )

    else:
        form = AppointmentForm()

    return render(
        request,
        "book_appointment.html",
        {
            "form": form,
        }
    )