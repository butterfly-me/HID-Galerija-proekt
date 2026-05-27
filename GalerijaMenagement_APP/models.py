from django.contrib.auth.models import User
from django.db import models


class Umetnici(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=100, null=True, blank=True)
    brDela = models.IntegerField(null=True, blank=True)

    def __str__(self):
        return self.name


class Izlozbi(models.Model):
    name = models.CharField(max_length=100, null=True, blank=True)
    datum = models.DateTimeField(null=True, blank=True)
    mesto = models.CharField(max_length=100, null=True, blank=True)
    image = models.ImageField(upload_to='images/', null=True, blank=True)


    def __str__(self):
        return self.name


class Dela(models.Model):
    name = models.CharField(max_length=100, null=True, blank=True)

    # Едно дело има еден автор -> ForeignKey оди во Dela
    avtor = models.ForeignKey(Umetnici, on_delete=models.CASCADE, related_name='dela')

    # Едно дело е на една изложба -> ForeignKey оди во Dela
    izlozba = models.ForeignKey(Izlozbi, on_delete=models.CASCADE, related_name='dela')

    def __str__(self):
        return self.name