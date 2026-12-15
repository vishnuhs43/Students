from django.db import models

from django.contrib.auth.models import AbstractUser

# Create your models here.


class rolechoices(models.TextChoices):

    ADMIN = 'Admin', 'Admin'

    STUDENT = 'Student','Student'

class Profile(AbstractUser):

    role = models.CharField(max_length=20, choices=rolechoices.choices)

    class Meta:

        verbose_name = 'Students'

        verbose_name_plural = 'Students'

    def __str__(self):



        return self.first_name if self.first_name else self.username
