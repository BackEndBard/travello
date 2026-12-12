from django.contrib import admin
from .models import Booking, Destination, Enquiry


@admin.register(Destination)
class DestinationAdmin(admin.ModelAdmin):
    list_display = ("name", "city", "price", "offer")
    list_filter = ("offer",)


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ("user", "name", "email", "travellers", "total_price", "status", "created_at")
    list_filter = ("status",)


@admin.register(Enquiry)
class EnquiryAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "subject", "created_at")