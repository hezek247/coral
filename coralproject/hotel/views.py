from django.shortcuts import render,get_object_or_404
from .models import *


# from .models import Hotel,HotelStatus

# Create your views here.
def home(request):
    return render(request,'index.html')

def hotel(request):
    hotels = Hotel.objects.all()
    return render(request,'hotels.html',{'hotels':hotels})

def room(request,pk):
    hotels = Hotel.objects.get(id=pk)
    rooms = hotels.rooms.all()
    # rooms = Room.objects.filter()
    return render(request,'room.html',{'rooms':rooms,'hotels':hotels})

def booking(request,pk):
    room_booking = Room.objects.get(id=pk)
    return render(request,'booking.html',{'room':room_booking})