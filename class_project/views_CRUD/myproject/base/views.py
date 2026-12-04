from django.shortcuts import render
from .models import *

# Create your views here.

def home(request):
    d = None

    if request.method == 'POST':
        print(request.POST)

        a = request.POST.get('name')
        b = request.POST.get('cgpa')

        print(a, b)

        # obj = student(sname=a, cgpa=b)
        # obj.save()
        if a and b:
            student.objects.create(
                sname = a,
                cgpa = b
            )
    d = student.objects.all()        
    return render(request,'home.html',{'data':d})

def update(request):
    return render(request,'update.html')