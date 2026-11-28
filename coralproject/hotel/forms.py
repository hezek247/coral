from django.forms import ModelForm
from .models import *

class BookingForm(ModelForm):
    model = Booking
    fields = '__all__'