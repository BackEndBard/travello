

from django.urls import path
from . import views

#for mapping various urls, we are creating list inside which we will map all the urls..inside we will specify mapping
urlpatterns = [
    path('register/', views.register, name='register'),  #whenever someone call for the registration, that is what we are doing here, we need to handle it with some function, so we call function 'register'.. and when we will call the registration ,it will call register function inside views.py file, it will display registration page on the homepage
    path('login/', views.login, name='login'),  # similar mapping for login page
    path('logout/', views.logout, name='logout'),  # mapping for logout
    
]