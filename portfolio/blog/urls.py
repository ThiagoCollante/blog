from django.urls import path
from . import views

urlpatterns = [
    # This pattern will match the URL /blog/
    path('', views.blog_home, name='blog_home'),
]