from django.contrib import admin
from .models import Injector, ServiceType, Order, Appointment

admin.site.site_header = '⚙️ InjectorPro — Панель администратора'
admin.site.site_title = 'InjectorPro Admin'
admin.site.index_title = 'Управление сайтом'


@admin.register(Injector)
class InjectorAdmin(admin.ModelAdmin):
    list_display = ['name', 'brand', 'part_number', 'price', 'condition', 'stock', 'is_available']
    list_editable = ['price', 'stock', 'is_available']
    list_filter = ['brand', 'condition', 'is_available']
    search_fields = ['name', 'brand', 'part_number']


@admin.register(ServiceType)
class ServiceTypeAdmin(admin.ModelAdmin):
    list_display = ['name', 'price', 'duration', 'is_active']
    list_editable = ['price', 'is_active']
    search_fields = ['name']


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'injector', 'quantity', 'total_price', 'status', 'created_at']
    list_editable = ['status']
    list_filter = ['status']
    search_fields = ['user__username', 'injector__name']
    readonly_fields = ['created_at']


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'service', 'date', 'time', 'car_model', 'status', 'created_at']
    list_editable = ['status']
    list_filter = ['status', 'service']
    search_fields = ['user__username', 'car_model']
    readonly_fields = ['created_at']
