from django.urls import path
from .views import home,about,feedback,post_create
urlpatterns = [
    path('',home,name='home'),
    path('about/',about,name='about'),
    path('feedback/',feedback,name='feedback'),
    path('post/',post_create,name='post'),

]