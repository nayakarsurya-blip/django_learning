from django.db import models

class Employees(models.Model):
    emp_name = models.CharField(max_length=50)
    email = models.CharField(max_length=100)
    salary = models.IntegerField()
    dept = models.CharField(max_length=50)

    def __str__(self):
        return self.emp_name
# Create your models here.
