from django.contrib import admin
from .models import Package, Booking, Accommodation


@admin.register(Package)
class PackageAdmin(admin.ModelAdmin):
    list_display = ('name', 'location', 'duration', 'price', 'is_active')
    list_filter = ('location', 'is_active')
    search_fields = ('name', 'location')


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('name', 'package', 'get_destination', 'email', 'phone', 'booking_date')
    list_filter = ('package',)
    search_fields = ('name', 'email', 'phone')

    def get_destination(self, obj):
        return obj.package.location
    get_destination.short_description = 'Destination'


@admin.register(Accommodation)
class AccommodationAdmin(admin.ModelAdmin):
    list_display = ('name', 'location', 'type', 'price_per_night', 'available')
    list_filter = ('location', 'type')
    search_fields = ('name', 'location')
