from django.urls import path
from . import api_views as v

urlpatterns = [
    path('destinations/', v.DestinationList.as_view()),
    path('destinations/<int:pk>/', v.DestinationDetail.as_view()),
    path('bookings/', v.BookingList.as_view()),
    path('bookings/<int:pk>/', v.BookingDetail.as_view()),
    path('enquiry/', v.EnquiryCreate.as_view()),
    path('auth/register/', v.RegisterView.as_view()),
    path('auth/login/', v.LoginView.as_view()),
    path('auth/logout/', v.LogoutView.as_view()),
]