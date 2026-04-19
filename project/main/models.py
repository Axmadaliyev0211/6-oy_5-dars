from django.db import models
from datetime import datetime


class Brand(models.Model):
    name = models.CharField(max_length=100, unique=True)
    
    
    def __str__(self):
        return self.name
    
    
    def __repr__(self):
        return f"Pk: {self.pk}. Name: {self.name}"
    
    
class Car(models.Model):
    name = models.CharField(max_length=100)
    year = models.PositiveSmallIntegerField()
    color = models.CharField(max_length=20)
    address = models.TextField()
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)
    brand = models.ForeignKey(Brand, on_delete=models.CASCADE)
    
    
    def __str__(self):
        return self.name
    
    
    def __repr__(self):
        return f"Pk: {self.pk}. Name: {self.name}"
    
    

    

