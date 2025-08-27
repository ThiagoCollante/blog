from django.http import HttpResponse

# Create your views here.
def blog_home(request):
    return HttpResponse("<h1>Welcome to the Blog</h1>")