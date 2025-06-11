from django.contrib import admin
from django.contrib.auth.models import User
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin

from .models import UserProfile, Address

# 👤 پروفایل کاربر را به صورت اینلاین زیر User نمایش می‌دهیم
class UserProfileInline(admin.StackedInline):
    model = UserProfile
    can_delete = False
    verbose_name_plural = 'پروفایل کاربر'

# 🎯 اکستنشن UserAdmin برای نمایش اطلاعات پروفایل
class UserAdmin(BaseUserAdmin):
    inlines = (UserProfileInline,)

# جایگزین کردن UserAdmin پیش‌فرض با ورژن کاستوم
admin.site.unregister(User)
admin.site.register(User, UserAdmin)

# 📦 مدل آدرس‌ها
@admin.register(Address)
class AddressAdmin(admin.ModelAdmin):
    list_display = ('user', 'title', 'city', 'postal_code', 'country')
    search_fields = ('user__username', 'city', 'postal_code', 'title')
    list_filter = ('city', 'country')
