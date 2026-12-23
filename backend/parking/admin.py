from django.contrib import admin
from .models import ParkingZone, ParkingSpot, Vehicle, Reservation


@admin.register(ParkingZone)
class ParkingZoneAdmin(admin.ModelAdmin):
    list_display = ("name", "operator", "hourly_rate", "opening_time", "closing_time")


@admin.register(ParkingSpot)
class ParkingSpotAdmin(admin.ModelAdmin):
    list_display = ("spot_number", "zone", "spot_type", "is_active")
    list_filter = ("zone", "spot_type", "is_active")


@admin.register(Vehicle)
class VehicleAdmin(admin.ModelAdmin):
    list_display = ("plate_number", "vehicle_type", "driver")


@admin.register(Reservation)
class ReservationAdmin(admin.ModelAdmin):
    list_display = ("driver", "spot", "start_time", "end_time", "total_price", "status")
    readonly_fields = ("total_price",)






