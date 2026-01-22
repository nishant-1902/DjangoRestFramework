from django .http import HttpResponse

def home_page(request):
    return HttpResponse("This is My Home Page")