from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('pune/', views.pune, name='pune'),
    path('hyderabad/', views.hyderabad, name='hyderabad'),
    path('bangalore/', views.bangalore, name='bangalore'),
    path('jodhpur/', views.jodhpur, name='jodhpur'),
    path('jaipur/', views.jaipur, name='jaipur'),
    path('mumbai/', views.mumbai, name='mumbai'),
    path('bengaluru/', views.bangalore, name='bengaluru'),
    path('surat/', views.surat, name='surat'),
    path('city/<slug:name>/', views.city_page, name='city'),
]