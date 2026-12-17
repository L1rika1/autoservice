from django.shortcuts import render, redirect, get_object_or_404
from .models import Booking
from .forms import BookingForm


def booking_list(request):
    bookings = Booking.objects.order_by('date_time')
    return render(request, 'booking/booking_list.html', {'bookings': bookings})


def booking_detail(request, pk):
    booking = get_object_or_404(Booking, pk=pk)
    return render(request, 'booking/booking_detail.html', {'booking': booking})


def booking_create(request):
    form = BookingForm(request.POST or None)
    if form.is_valid():
        booking = form.save()
        return redirect('booking_detail', pk=booking.pk)
    return render(request, 'booking/booking_form.html', {'form': form, 'title': 'Новая запись'})


def booking_update(request, pk):
    booking = get_object_or_404(Booking, pk=pk)
    form = BookingForm(request.POST or None, instance=booking)
    if form.is_valid():
        form.save()
        return redirect('booking_detail', pk=booking.pk)
    return render(request, 'booking/booking_form.html', {'form': form, 'title': 'Изменить запись'})


def booking_delete(request, pk):
    booking = get_object_or_404(Booking, pk=pk)
    if request.method == 'POST':
        booking.delete()
        return redirect('booking_list')
    return render(request, 'booking/booking_confirm_delete.html', {'booking': booking})