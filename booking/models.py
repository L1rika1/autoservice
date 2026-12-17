from django.db import models


class Service(models.Model):
    name = models.CharField('Название', max_length=100)
    price = models.PositiveIntegerField('Цена')

    def __str__(self):
        return self.name


class Booking(models.Model):
    client_name = models.CharField('Имя клиента', max_length=100)
    phone = models.CharField('Телефон', max_length=20)
    car = models.CharField('Автомобиль', max_length=100)
    date_time = models.DateTimeField('Дата и время')
    service = models.ForeignKey(Service, on_delete=models.PROTECT, verbose_name='Услуга')

    def __str__(self):
        return f'{self.client_name}, {self.car}'