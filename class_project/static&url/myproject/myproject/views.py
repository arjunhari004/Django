from django.shortcuts import render

def home(request):
    return render(request,'home.html') #Accepts 2 parameters


def about(request):
    return render(request,'about.html')


def profile(request):
    return render(request,'profile.html')