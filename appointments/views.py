from django.contrib import messages
from django.shortcuts import render, redirect

from .forms import AppointmentForm


def home(request):
    return render(request, "home.html")


def book_appointment(request):

    if request.method == "POST":
        form = AppointmentForm(request.POST)

        if form.is_valid():
            form.save()

            messages.success(
                request,
                "Your appointment has been booked successfully!"
            )

            return redirect("book_appointment")

    else:
        form = AppointmentForm()

    return render(
        request,
        "book_appointment.html",
        {"form": form}
    )