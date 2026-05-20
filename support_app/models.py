from django.db import models

# Create your models here.
class Drivers(models.Model):
    name = models.CharField(max_length=100)
    surname = models.CharField(max_length=100)
    address = models.CharField(max_length=100)
    phone = models.CharField(max_length=100)
    email = models.CharField(max_length=100)
    joined_on = models.DateField(auto_now_add=True)

    class Meta:
        ordering = ('name',)
        def __str__(self):
            return self.name

