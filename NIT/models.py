from django.db import models

class Student(models.Model):
    username = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    age = models.CharField(max_length=3, default="20")  
    dob = models.DateField()              
    password = models.CharField(max_length=100)

    def __str__(self):
        return self.username


class Staff(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    staff_id = models.CharField(max_length=10)

    def __str__(self):
        return self.name
