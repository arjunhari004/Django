
from django.shortcuts import render

# Movie Details

movie_data = [
    {
        'id': 1,
        'name': 'KGF-Chapter-1',
        'year': 2018,
        'rating': 9.5,
        'genre': 'Action',
        'image': 'images/kgf.jpg',
        'duration': 155,
        'director': 'Prashanth Neel',
        'language': 'Malayalam',
        'top': True
    },
    {
        'id': 2,
        'name': 'Bahubali',
        'year': 2015,
        'rating': 9,
        'genre': 'Drama',
        'image': 'images/bahubali.jpg',
        'duration': 180,
        'director': 'SS Rajamouli',
        'language': 'Telugu',
        'top': False
    },
    {
        'id': 3,
        'name': 'Pathan',
        'year': 2023,
        'rating': 8,
        'genre': 'Drama',
        'image': 'images/PATHAN.jpg',
        'duration': 165,
        'director': 'Siddharth Anand',
        'language': 'Hindi',
        'top': False
    },
    {
        'id': 4,
        'name': 'RRR',
        'year': 2022,
        'rating': 9.2,
        'genre': 'Drama',
        'image': 'images/RRR.jpg',
        'duration': 170,
        'director': 'SS Rajamouli',
        'language': 'Telugu',
        'top': False
    },
    {
        'id': 5,
        'name': 'Interstellar',
        'year': 2014,
        'rating': 8.2,
        'genre': 'Sci-Fi',
        'image': 'images/inter.jpg',
        'duration': 180,
        'director': 'Nolan',
        'language': 'English',
        'top': True
    },
    {
        'id': 6,
        'name': 'Doomsday',
        'year': 2026,
        'rating': 'Releasing date 18-12-2026',
        'genre': 'Drama',
        'image': 'images/dooms.jpg',
        'duration': 170,
        'director': 'Anthony and Joe Russo',
        'language': 'English',
        'top': True
    }
]


# Home Page

def home(request):

    top = []

    for i in movie_data:
        if i['top'] == True:
            top.append(i)

    return render(request, 'home.html', {'data': top})


# All Movies Page

def movies(request):

    return render(request, 'movies.html', {'data': movie_data})


# Movie Details Page

def details(request, id):

    context = None

    for i in movie_data:
        if i['id'] == id:
            context = i
            break

    return render(request, 'details.html', {'data': context})


# Genre Page

def gen(request, genre):

    data = []

    for i in movie_data:
        if i['genre'] == genre:
            data.append(i)

    return render(request, 'gen.html', {'data': data, 'genre': genre})
