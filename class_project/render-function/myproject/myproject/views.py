from django.shortcuts import render

# step 1.First thing After creating the template folder is to  register it in the settings of the django project (which is present in the root directory folder)
# 2.create the html files

from django.shortcuts import render

def home(request):
    print("this is the request from the browser:", request)
    return render(request, "home.html")


def main(req):
    print("this is the request from the browser:", req)
    return render(req, "main.html")


def profile(pro):
    print("this is the request from the browser:", pro)
    return render(pro, "profile.html")


def register(register):
    print("this is the request from the browser:", register)
    return render(register, "register.html")

'''
1.register -> register.html -> this is register page and give your detail below from the registration
2. profile -> profile.html -> profile page and you can find your details here watch your details


'''