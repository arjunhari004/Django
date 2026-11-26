from django.shortcuts import render

# Create your views here.

from django.shortcuts import render

# Create your views here.
movie_data=[
    {
        'id':'1',
        'name':'KGF-Chapter-1',
        'year':0,
        'rating':9.5,
        'genr':'Action',
        'image':'images/kgf.jpg',
        'duration':155,
        'director':'Prashanth Neel',
        'language':'Malayalam',
        'top':True
    },
    {
            'id':'2',
            'name':'Bahubali',
            'year':2015,
            'rating':9,
            'genr':'Drama',
            'image':'images/bahubali.jpg',
            'duration':180,
            'director':'SS Rajamouli',
            'language':'Telegu',
            'top':False
        },
    {
            'id':'3',
            'name':'Patan',
            'year':2023,
            'rating':8,
            'genr':'Drama',
            'image':'images/PATHAN.jpg',
            'duration':165,
            'director':'Siddharth Anand',
            'language':'Hindi',
            'top':False
        },
    {
            'id':'4',
            'name':'RRR',
            'year':2022,
            'rating':9.2,
            'genr':'Drama',
            'image':'images/RRR.jpg',
            'duration':170,
            'director':'SS Rajamouli',
            'language':'Telugu',
            'top':False
        },
     {
                'id':'5',
                'name':'Interstellar',
                'year':2014,
                'rating':8.2,
                'genr':'Sci-Fi',
                'image':'images/inter.jpg',
                'duration':180,
                'director':'Nolan',
                'language':'English',
                'top':True
            },
     {
                'id':'6',
                'name':'Doomsday',
                'year':2026,
                'rating':'Releasing date 18-12-2026',
                'genr':'Drama',
                'image':'images/dooms.jpg',
                'duration':170,
                'director':'Anthony and Joe Russo',
                'language':'English',
                'top':True
            }                   
]

def home(request):
    top =[]
    for i in movie_data:
        if i['top'] == True:
            top.append(i)

    return render(request,'home.html',{'data':top})

def movies(request):
    return render(request,'movies.html',{'data':movie_data})