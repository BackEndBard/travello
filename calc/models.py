from django.db import models


class TripEstimate(models.Model):
    destination_name = models.CharField(max_length=120)
    travelers = models.PositiveIntegerField(default=1)
    days = models.PositiveIntegerField(default=1)
    per_day_cost = models.DecimalField(max_digits=10, decimal_places=2)
    total_cost = models.DecimalField(max_digits=12, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.destination_name} (₹{self.total_cost})"