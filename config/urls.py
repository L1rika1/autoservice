from django.contrib import admin
from django.urls import path
from booking import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('prices/', views.price_list, name='price_list'),
    path('contacts/', views.contacts, name='contacts'),
    path('bookings/', views.booking_list, name='booking_list'),
    path('booking/<int:pk>/', views.booking_detail, name='booking_detail'),
    path('booking/add/', views.booking_create, name='booking_create'),
    path('booking/<int:pk>/edit/', views.booking_update, name='booking_update'),
    path('booking/<int:pk>/delete/', views.booking_delete, name='booking_delete'),
]