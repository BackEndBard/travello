"""
URL configuration for coder project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path
from travello import views as travello_views
from calc import views as calc_views

urlpatterns = [
    path("", travello_views.index, name="index"),
    path("index.html", travello_views.index, name="index_html"),
    path("about/", travello_views.about, name="about"),
    path("about.html", travello_views.about, name="about_html"),
    path("destinations/", travello_views.destinations_page, name="destinations"),
    path("destinations.html", travello_views.destinations_page, name="destinations_html"),
    path("news/", travello_views.news, name="news"),
    path("news.html", travello_views.news, name="news_html"),
    path("contact/", travello_views.contact, name="contact"),
    path("contact.html", travello_views.contact, name="contact_html"),
    # City routes
    path("pune/", travello_views.city_detail, {"city_name": "pune"}, name="pune"),
    path("hyderabad/", travello_views.city_detail, {"city_name": "hyderabad"}, name="hyderabad"),
    path("bangalore/", travello_views.city_detail, {"city_name": "bangalore"}, name="bangalore"),
    path("jodhpur/", travello_views.city_detail, {"city_name": "jodhpur"}, name="jodhpur"),
    path("jaipur/", travello_views.city_detail, {"city_name": "jaipur"}, name="jaipur"),
    path("mumbai/", travello_views.city_detail, {"city_name": "mumbai"}, name="mumbai"),
    path('city/<slug:name>/', travello_views.city_page, name='city'),
    # Apps
    path("calc/", calc_views.estimate_trip, name="calc"),
    path("accounts/", include("accounts.urls")),
    path("admin/", admin.site.urls),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)