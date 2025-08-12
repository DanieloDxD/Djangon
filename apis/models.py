#from django.db import models
from mongoengine import Document, FloatField, DateTimeField
# Create your models here.
from datetime import datetime
class Sensor(Document):
    temperatura = FloatField() 
    humedad = FloatField()    
    create_at = DateTimeField(default=datetime.utcnow)
    update_at = DateTimeField(default=datetime.utcnow)