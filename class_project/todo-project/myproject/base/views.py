from django.shortcuts import render, redirect
from django.contrib import messages
from .models import home

def home_page(request):
    r = home.objects.all()
    return render(request, 'home.html', {'data': r})

def add(request):
    if request.method == 'POST':
        a = request.POST['task']
        b = request.POST['desc']

        home.objects.create(
            task=a,
            desc=b
        )

        messages.success(request, 'Task created successfully')
        return redirect('home')

    return render(request, 'add.html')

def update_h(request,pk):
    r = home.objects.get(id=pk)
    return render(request,'update.html',{'data':r})