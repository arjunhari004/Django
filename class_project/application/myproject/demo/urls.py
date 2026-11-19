from django.urls import path
from.views import *

urlpatterns = [
    path('branch/',branch,name='branch'),
]