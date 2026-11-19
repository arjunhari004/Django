from django.shortcuts import render

# Create your views here.

def branch(request):
    return render(request,'branch.html')