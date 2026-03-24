from django.urls import path
from .views import home,about,register,feedback,post_detail
from django.contrib.auth.views import LoginView,LogoutView
urlpatterns = [
    path('',home,name='home'),
    path('about/',about,name='about'),
    path('register/',register,name='register'),
    path('login/',LoginView.as_view(template_name='login.html'),name='login'),
    path('logout/',LogoutView.as_view(),name='logout'),
    path('feedback/',feedback,name='feedback'),
    path('post_detail/',post_detail,name='post_detail'),

]