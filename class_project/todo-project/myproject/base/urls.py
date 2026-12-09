from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_page, name='home'),
    path('add/', views.add, name='add'),
     path('update_h/int:pk/', views.update_h, name='update_h'),
]