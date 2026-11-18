from django.shortcuts import render


def home(request):
    return render(request,'home.html')


def std(request,idno):
  
    match idno :
        case 1:
            return render(request,'std1.html')
        case 2:
            return render(request,'std2.html')
        case 3 :
            return render(request,'std3.html')
        case 4 :
            return render(request,'std4.html')
        case 5 :
            return render(request,'std5.html')
    return render(request,'home.html')

# def std1(request):
#     return render(request,'std1.html')

# def std2(request):
#     return render(request,'std2.html')

# def std3(request):
#     return render(request,'std3.html')

# def std4(request):
#     return render(request,'std4.html')

# def std5(request):
#     return render(request,'std5.html')

def names(request,n):
    if n == 'akshay':
        return HttpResponse('Hellonakshay')