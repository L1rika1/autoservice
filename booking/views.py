from django.http import HttpResponse


def home(request):
    return HttpResponse('Запись в автосервис')