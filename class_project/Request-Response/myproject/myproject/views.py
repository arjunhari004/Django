from django.http import HttpResponse

def home(request):
    return HttpResponse("This is our first response for the request")

def about(req):
    print(req)
    data="This is our second response to the browser"
    return HttpResponse(data)

def main(hello):
    print(hello)
    data="This is our second response to the browser"
    return HttpResponse(data)