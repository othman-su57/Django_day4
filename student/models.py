from django.db import models

# Create your models here.
class Student (models.Model): 
    name = models.CharField(max_length=20 , default = "anonymous")
    age = models.IntegerField()
    img = models.ImageField(upload_to= "media/students/" , null = True)
    def __str__(self):
        return self.name

    
