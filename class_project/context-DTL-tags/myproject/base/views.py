from django.shortcuts import render

# Create your views here.
# context is sending the data from views to html
def home(request):
    # d = {
    #     'name':'tom',
    #     'age':20
    # }
    # l = [32,34,45,66,7,33]
    # # {'dict':{'name':'tom','age':20}}

    # details = [
    #     {'name':'tom','age':12},
    #     {'name':'to','age':32},
    #     {'name':'abhi','age':28},
    #     {'name':'arjun','age':22},

    
    # ]

    # return render(request,'home.html',{'data':l,'dict':d})

        data = {
        'd1': {'name': 'Iron Man', 'age': 40},
        'd2': {'name': 'captain steve', 'age': 111},
        'd3': {'name': 'black panther', 'age': 30},
        'd4': {'name': 'peter parker', 'age': 25},
        'd5': {'name': 'Hulk', 'age': 35},
    }


        return render(request,'home.html', {'data':data})
    # return render(request,'home.html',{'data':details,'dict':d})


    # data = { 
    #     'd1':{'name':'Iron Man','age':40},
    #     'd2':{"name":'capitan steve','age':111}, 
    #     'd3':{'name':'black panther','age':30}, 
    #     'd4':{'name':'peter parker','age':25}, 
    #     'd5':{'name':'Hulk','age':35}, }




#1.for loop to display all the details
# 2.if-elif-else conditions
# 3.details of iron man:{'name':'Iron Man','age':40}