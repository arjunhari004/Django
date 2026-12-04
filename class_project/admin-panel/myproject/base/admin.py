from django.contrib import admin
from .models import *

# Register your models here.


class studentadmin(admin.ModelAdmin):
    list_display = ['sname','dept','age']
    search_fields = ['sname','age']
    list_filter = ['dept']



admin.site.register(student,studentadmin)