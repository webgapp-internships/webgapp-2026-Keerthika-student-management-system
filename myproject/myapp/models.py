from django.db import models


class Student(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField(default=0)
    dob = models.DateField(blank=True,null=True)
    register_number = models.IntegerField(default=0)
    email = models.EmailField(default='')

    