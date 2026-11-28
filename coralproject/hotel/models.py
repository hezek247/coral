from django.db import models
from django.contrib.auth.models import User


class Hotel(models.Model):
    name = models.CharField(max_length=200)

    def __str__(self):
        return self.name

class Room(models.Model):
    name = models.CharField(max_length=200,blank=True,default='')
    STATUS = (('Open','Open'),('Booked','Booked'))
    owner = models.ForeignKey(User,on_delete=models.SET_NULL,null=True,blank=True)
    hotel = models.ForeignKey(Hotel,on_delete=models.CASCADE,related_name='rooms')
    status = models.CharField(max_length=20,choices=STATUS,default='Open')
    price = models.DecimalField(max_digits=10,decimal_places=2)
    pics = models.ImageField(upload_to='hotel/images/',blank=True,null=True)
    created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name}:{self.status}"

class Booking(models.Model):
    STATUS = (('Open','Open'),('Booked','Booked'))
    book_state = models.BooleanField()
    


