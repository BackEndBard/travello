from django.urls import path
from .views import ProjectListCreateView, ContactCreateView

urlpatterns = [
    path('projects/', ProjectListCreateView.as_view()),
    path('contact/', ContactCreateView.as_view()),
]
from django.http import HttpResponse

def home(request):
    return HttpResponse("Travello Backend is Running 🚀")
from django.contrib import admin
from django.urls import path, include
from . import urls  # remove if already present

urlpatterns = [
    path('', home),   # 👈 this line added
    path('admin/', admin.site.urls),
    path('api/', include('api.urls')),
]

