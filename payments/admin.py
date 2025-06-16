from django.contrib import admin
from .models import Payment

# @admin.register(Payment)
# class PaymentAdmin(admin.ModelAdmin):
#     list_display = ['id', 'user', 'order_id', 'amount', 'paid_at','status']  # اصلاح فیلدها
#     list_filter = ['paid_at', 'status']  # اصلاح فیلدها
#     search_fields = ['user', 'order_id']
#     ordering = ['paid_at']