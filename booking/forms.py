from django import forms
from django.utils import timezone
from .models import Booking


class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ['client_name', 'phone', 'car', 'date_time', 'service']
        widgets = {
            'date_time': forms.DateTimeInput(
                attrs={'type': 'datetime-local'},
                format='%Y-%m-%dT%H:%M',
            ),
        }

    def clean_phone(self):
        phone = self.cleaned_data['phone']
        digits = [char for char in phone if char.isdigit()]
        if len(digits) < 7:
            raise forms.ValidationError('В телефоне должно быть не меньше 7 цифр.')
        return phone

    def clean_date_time(self):
        date_time = self.cleaned_data['date_time']
        if date_time < timezone.now():
            raise forms.ValidationError('Нельзя записаться на прошедшее время.')
        return date_time