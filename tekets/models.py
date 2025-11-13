from django.db import models 
from django.db.models.signals import post_save
from django.dispatch import receiver
from rest_framework.authtoken.models import Token 
from django.conf import settings

# Create your models here.
# # {حجز الصاله class.reservatio  }
# {جيست او كاستمر class.guest. name . email. date. time }..    
# {class.movie ,  hall , time , date , seat , price}

class Movie(models.Model):
    movie_name= models.CharField( max_length=50)
    description = models.TextField(max_length=100)
    hall=models.CharField(max_length=50)
    date=models.DateField(max_length=10)
    time=models.TimeField(max_length=10)
    def __str__(self):
        return self.movie_name # بدل "Guest object (3)" هتظهر "Mahmoud" مثلاً

  
class Guest(models.Model):
    name=models.CharField(max_length=10 )    
    mobile=models.CharField(max_length=15)
    email=models.EmailField(max_length=20)
    def __str__(self):
        return self.name  

 
class Reservation(models.Model):    
    guest=models.ForeignKey(Guest, related_name='reservation' , on_delete=models.CASCADE)
    movie=models.ForeignKey(Movie, related_name='reservation' ,on_delete=models.CASCADE)
    def __str__(self):
               return f"{self.guest.name} - {self.movie.movie_name}"
           
           
           
class Post(models.Model):
    author=models.ForeignKey(settings.AUTH_USER_MODEL , on_delete=models.CASCADE)
    title=models.CharField(max_length=100,)
    body=models.TextField(max_length=200)
   
    
    
    
    
@receiver(post_save , sender=settings.AUTH_USER_MODEL)   
def tokensignale(sender, created, instance,**kwargs ):
    if created:
     Token.objects.create(user=instance)
          