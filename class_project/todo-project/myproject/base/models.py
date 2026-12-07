from django.db import models

# Create your models here.

class home(models.Model):
    task = models.CharField(max_length=30)
    desc = models.TextField(max_length=400)
    def __str__(self):
        return self.task


class complete(models.Model):
    task = models.CharField(max_length=30)
    desc = models.TextField(max_length=400)
    def __str__(self):
        return self.task


class bin(models.Model):
    task = models.CharField(max_length=30)
    desc = models.TextField(max_length=400)
    def __str__(self):
        return self.task