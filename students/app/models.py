from django.db import models


# Create your models here.
class Student(models.Model):

    name = models.CharField(max_length=100)

    roll_number = models.CharField(max_length=20, unique=True)

    course = models.CharField(max_length=100)

    age = models.PositiveIntegerField()

    place = models.CharField(max_length=100)

    active_status = models.BooleanField(default=True)

    def __str__(self):
        
        return self.name
