from django.contrib import messages
from django.shortcuts import redirect, render

from .forms import AppointmentForm


def home(request):
    return render(request, "home.html")


def book_appointment(request):
    if request.method == "POST":
        form = AppointmentForm(request.POST)

        if form.is_valid():
            appointment = form.save()

            messages.success(
                request,
                f"Appointment booked successfully for {appointment.customer_name}!"
            )

            return redirect("book_appointment")

    else:
        form = AppointmentForm()

    return render(
        request,
        "book_appointment.html",
        {"form": form}
    )