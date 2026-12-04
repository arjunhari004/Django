from django.db import models

# Create your models here.
class student(models.Model):
    sname = models.CharField(max_length=40)
    dept = models.CharField(max_length=10)
    age = models.PositiveIntegerField()
    branch = models.CharField(max_length=12)


    #python manage.py makemigrations---->covert python to sql
    #python manage.py migrate ---> apply the sql code to database
    #python manage.py sqlmigrate app_name file_no ---> to see the Generated sql code from python code
    #python manage.py createsuperuser ---> used to create super user credentials