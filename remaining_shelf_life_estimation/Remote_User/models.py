from django.db import models

# Create your models here.
from django.db.models import CASCADE


class ClientRegister_Model(models.Model):
    username = models.CharField(max_length=30)
    email = models.EmailField(max_length=30)
    password = models.CharField(max_length=10)
    phoneno = models.CharField(max_length=10)
    country = models.CharField(max_length=30)
    state = models.CharField(max_length=30)
    city = models.CharField(max_length=30)


class shelf_life_estimation(models.Model):

    Fid= models.CharField(max_length=3000)
    Datesk= models.CharField(max_length=3000)
    Item_Name= models.CharField(max_length=3000)
    Departure_Date= models.CharField(max_length=3000)
    From_Source= models.CharField(max_length=3000)
    To_Destination= models.CharField(max_length=3000)
    Logistics_Name= models.CharField(max_length=3000)
    Temp= models.CharField(max_length=3000)
    Oxygen= models.CharField(max_length=3000)
    Carbon_Dioxide= models.CharField(max_length=3000)
    ethylene= models.CharField(max_length=3000)
    damage_due_to_vibration= models.CharField(max_length=3000)
    Humidity= models.CharField(max_length=3000)
    Prediction= models.CharField(max_length=3000)

class detection_accuracy(models.Model):

    names = models.CharField(max_length=300)
    ratio = models.CharField(max_length=300)

class detection_ratio(models.Model):

    names = models.CharField(max_length=300)
    ratio = models.CharField(max_length=300)



