from django.db import models

# Create your models here.
class Galleta(models.Model):
    FLAVOR_CHOICES = (
        ('CM','Chunky Many'),
        ('CP','Chip Cookie'),
    )
    name = models.CharField(max_length=50)
    flavor = models.CharField(max_length=50, choices=FLAVOR_CHOICES)