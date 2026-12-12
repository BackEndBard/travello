from django.urls import path
from . import views

#for mapping various urls, we are creating list inside which we will map all the urls..inside we will specify mapping
urlpatterns = [
    path('', views.home, name='home'),  #whenever someone call for the homepage, that is what we are doing here, we need to handle it wiwth some function, so we call function 'home'.. and when we will call the  homepage ,it will call home function inside views.py file, it will display "Hello World" on the homepage
    path('add', views.add, name='add')
]