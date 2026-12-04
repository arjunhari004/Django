from django.db import models

# Create your models here.

class student(models.Model):
    sname = models.CharField(max_length=40)
    cgpa = models.FloatField()

    def __str__(self):
        return self.sname