from django.urls import path
from. views import*

urlpatterns = [
    path('',home,name='home'),
    path('about/',about,name='about'),
    path('booking/',booking,name='booking'),
    path('events/',events,name='events'),
    path('contact/',contact,name='contact'),
]

