from django.urls import path
from .views import *

urlpatterns = [
    path('', home, name='home'),
    path('movies/', movies, name='movies'),
    path('details/<int:id>', details, name='details'),
    path('genre/<str:genre>/', gen, name='gen'),
]