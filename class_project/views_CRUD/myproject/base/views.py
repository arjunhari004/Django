from django.shortcuts import render,redirect
from .models import *

def home(request):
    d = None

    if request.method == 'POST':
        print(request.POST)

        a = request.POST.get('name')
        b = request.POST.get('cgpa')

        print(a, b)

        if a and b:
            student.objects.create(
                sname=a,
                cgpa=b
            )

    d = student.objects.all()

    return render(request, 'home.html', {'data': d})


def update(request, pk):
    r = student.objects.get(id=pk)
    if request.method == 'POST':
        a= request.POST['name']
        b= request.POST['cgpa']
        # print(a,b)
        if a and b :
            r.sname= a
            r.cgpa= b
            r.save()
            return redirect('home')
def delete(request, pk):
    r = student.objects.get(id=pk)
    r.delete()
    return redirect('home')
        
    return render(request, 'update.html', {'record': r})