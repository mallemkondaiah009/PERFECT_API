from django.db import models

class Employee(models.Model):
    name = models.CharField(max_length=50)
    job = models.CharField(max_length=50)
    salary = models.TextField()

    def __str__(self):
        return self.name
