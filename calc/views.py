from decimal import Decimal
from django.shortcuts import render
from .models import TripEstimate


def estimate_trip(request):
    result = None
    if request.method == "POST":
        destination_name = request.POST.get("destination_name", "Custom Trip").strip()
        travelers = int(request.POST.get("travelers", 1) or 1)
        days = int(request.POST.get("days", 1) or 1)
        per_day_cost = Decimal(request.POST.get("per_day_cost", "0") or "0")

        total_cost = per_day_cost * travelers * days
        result = TripEstimate.objects.create(
            destination_name=destination_name,
            travelers=travelers,
            days=days,
            per_day_cost=per_day_cost,
            total_cost=total_cost,
        )

    return render(request, "calc.html", {"result": result})