from . import views
from django.urls import path


urlpatterns = [
    path('',views.home,name='home'),
    path('hotel/',views.hotel,name='hotel'),
    path('room/<int:pk>',views.room,name='room'),
    path('booking/<int:pk>',views.booking,name='booking')
]