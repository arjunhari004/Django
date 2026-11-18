from django.shortcuts import render



def home(request):
    return render(request,'home.html')


def fashion(request,c='none'):
    match c:
        case 'mens':
            return render(request,'mens.html')
        case 'none':
            return render(request,'fashion.html')