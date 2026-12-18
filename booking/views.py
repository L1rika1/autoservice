from django.contrib import messages
from django.shortcuts import render, redirect, get_object_or_404
from .models import Booking, Service
from .forms import BookingForm


def home(request):
    return render(request, 'booking/home.html')


def price_list(request):
    services = Service.objects.order_by('name')
    return render(request, 'booking/price_list.html', {'services': services})


def contacts(request):
    return render(request, 'booking/contacts.html')


def booking_list(request):
    bookings = Booking.objects.order_by('date_time')
    return render(request, 'booking/booking_list.html', {'bookings': bookings})


def booking_detail(request, pk):
    booking = get_object_or_404(Booking, pk=pk)
    return render(request, 'booking/booking_detail.html', {'booking': booking})


def booking_create(request):
    initial = {'service': request.GET.get('service')}
    form = BookingForm(request.POST or None, initial=initial)
    if form.is_valid():
        booking = form.save()
        messages.success(request, 'Запись успешно создана!')
        return redirect('booking_detail', pk=booking.pk)
    return render(request, 'booking/booking_form.html', {'form': form, 'title': 'Новая запись'})


def booking_update(request, pk):
    booking = get_object_or_404(Booking, pk=pk)
    form = BookingForm(request.POST or None, instance=booking)
    if form.is_valid():
        form.save()
        messages.success(request, 'Запись изменена.')
        return redirect('booking_detail', pk=booking.pk)
    return render(request, 'booking/booking_form.html', {'form': form, 'title': 'Изменить запись'})


def booking_delete(request, pk):
    booking = get_object_or_404(Booking, pk=pk)
    if request.method == 'POST':
        booking.delete()
        messages.success(request, 'Запись удалена.')
        return redirect('booking_list')
    return render(request, 'booking/booking_confirm_delete.html', {'booking': booking})