from django.contrib import admin
from .models import MenuItem, Booking

@admin.register(MenuItem)
class MenuItemAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'is_available')

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('customer_name', 'date', 'time', 'party_size', 'table_number', 'created_at')
    list_filter = ('date',)
    search_fields = ('customer_name', 'customer_email')
