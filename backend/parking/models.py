from django.db import models

from decimal import Decimal

from django.conf import settings
from django.core.exceptions import ValidationError
from django.db import models


class ParkingZone(models.Model):
    operator = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="zones",
        limit_choices_to={"role": "operator"},
    )
    name = models.CharField(max_length=100)
    address = models.CharField(max_length=255)
    opening_time = models.TimeField()
    closing_time = models.TimeField()
    hourly_rate = models.DecimalField(max_digits=6, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class ParkingSpot(models.Model):
    class SpotType(models.TextChoices):
        STANDARD = "standard", "Standard"
        EV = "ev", "EV Charging"
        ACCESSIBLE = "accessible", "Accessible"

    zone = models.ForeignKey(ParkingZone, on_delete=models.CASCADE, related_name="spots")
    spot_number = models.CharField(max_length=10)
    spot_type = models.CharField(max_length=20, choices=SpotType.choices, default=SpotType.STANDARD)
    is_active = models.BooleanField(default=True)  # False = under maintenance

    class Meta:
        unique_together = ("zone", "spot_number")  # no duplicate spot numbers in one zone

    def __str__(self):
        return f"{self.zone.name} - Spot {self.spot_number}"


class Vehicle(models.Model):
    class VehicleType(models.TextChoices):
        CAR = "car", "Car"
        EV = "ev", "Electric Car"
        MOTORBIKE = "motorbike", "Motorbike"

    driver = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="vehicles",
        limit_choices_to={"role": "driver"},
    )
    plate_number = models.CharField(max_length=20, unique=True)
    vehicle_type = models.CharField(max_length=20, choices=VehicleType.choices, default=VehicleType.CAR)

    def __str__(self):
        return self.plate_number


class Reservation(models.Model):
    class Status(models.TextChoices):
        PENDING = "pending", "Pending"
        ACTIVE = "active", "Active"
        COMPLETED = "completed", "Completed"
        CANCELLED = "cancelled", "Cancelled"

    driver = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="reservations",
        limit_choices_to={"role": "driver"},
    )
    spot = models.ForeignKey(ParkingSpot, on_delete=models.CASCADE, related_name="reservations")
    vehicle = models.ForeignKey(Vehicle, on_delete=models.SET_NULL, null=True, blank=True)
    start_time = models.DateTimeField()
    end_time = models.DateTimeField()
    total_price = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PENDING)
    created_at = models.DateTimeField(auto_now_add=True)

    def clean(self):
        # 1. End must be after start
        if self.start_time and self.end_time and self.end_time <= self.start_time:
            raise ValidationError("End time must be after start time.")

        # 2. DOUBLE-BOOKING PREVENTION: no overlapping booking on the same spot
        overlapping = Reservation.objects.filter(
            spot=self.spot,
            start_time__lt=self.end_time,
            end_time__gt=self.start_time,
        ).exclude(status=self.Status.CANCELLED).exclude(pk=self.pk)

        if overlapping.exists():
            raise ValidationError("This spot is already booked for the selected time.")

    def save(self, *args, **kwargs):
        # Calculate price automatically: hours × hourly rate
        hours = Decimal((self.end_time - self.start_time).total_seconds()) / Decimal(3600)
        self.total_price = round(hours * self.spot.zone.hourly_rate, 2)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.driver} → {self.spot} ({self.status})"
