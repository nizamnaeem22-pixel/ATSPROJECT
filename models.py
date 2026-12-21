from django.db import models

class Profile(models.Model):
    Name = models.CharField(max_length=50)
    Email = models.EmailField(max_length=50)
    City = models.CharField()