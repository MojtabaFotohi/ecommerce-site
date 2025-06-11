from django.contrib import admin
from .models import Order, OrderItem

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'paid', 'created', 'updated']  # اصلاح فیلدها
    list_filter = ['paid', 'created']  # اصلاح فیلدها
    search_fields = ['user__username', 'id']
    ordering = ['-created']

@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):
    list_display = ['order', 'product', 'price', 'quantity']
