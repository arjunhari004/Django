from django.db import models

# Create your models here.
class course(models.Model):
    python = models.CharField(max_length=10)
    cname = models.CharField(max_length=5,null=True)
    # code = models.CharField(max_length=12)

'''
class course(models.Model):by inheriting the behaviour of a table from the 
filed_name(column_name) = models.datatype(constrains)
filed_name(column_name) = models.datatype(constrains)

'''

