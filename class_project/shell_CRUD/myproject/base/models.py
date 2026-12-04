from django.db import models

# Create your models here.
class food_items(models.Model):
    item_name = models.CharField(max_length=30)
    price = models.FloatField()
    availability = models.BooleanField(default=False)



'''

to activate the shell-python manage.py shell first execute this and next
to input the model nothing but the table command is--->>from base.models import food_items/*

CREATE
----------------------------------------------
1. using obj instance + save()
a=class(item_name='idly',price-40.0,availability=True)
a.save()

2nd possibility

b = food_items(item_name='idly',price-40.0,availability=True).save()


2.using create()

model_name.objects.create(
    item_name = 'plain_dosa'),
    price = 50.0,
    availability= True

3.Using bulk_create()

l = [food_items(item_name='vada',price=40.0,availability=True),
food_items(item_name='butter dosa',price=40.0,availability=True)]
food_items.objects.bulk_create(l)
'''    