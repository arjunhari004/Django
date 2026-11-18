"""
URL configuration for myproject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.contrib import admin
from django.urls import path
from .views import *

urlpatterns = [
    path("admin/", admin.site.urls),
    path('',home,name='home'), #name attribute is used to create relative path ''->this is route name
    path('std/<int:idno>',std,name='std') #std/<int:idno> -->this is main route to be mentioned to add all the std s
    
    
    # path('std1/',std1,name='std1'),
    # path('std2/',std2,name='std2'),
    # path('std3/',std3,name='std3'),
    # path('std4/',std4,name='std4'),
    # path('std5/',std5,name='std5'),
]
