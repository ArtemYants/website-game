from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class Publisher(models.Model):
    name = models.CharField(max_length=50, blank=True)
    country = models.CharField(max_length=50, blank=True)

    def __str__(self):
        return self.name

class games(models.Model):
    name = models.CharField(max_length=50, blank=True)
    year = models.IntegerField(blank=True)
    genre = models.CharField(max_length=20, blank=True)
    publisher = models.ForeignKey(Publisher, on_delete=models.CASCADE, null=True, blank=True)
    platform = models.CharField(max_length=50, blank=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)

    def __str__(self):
        return self.name    