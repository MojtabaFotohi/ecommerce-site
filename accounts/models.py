from django.conf import settings
from django.db import models
from django.contrib.auth.models import AbstractUser

# اگر بخواهید از User پیش‌فرض استفاده کنید، 
# این کلاس را نساخته و مستقیماً User را اکستنشن دهید.
class UserProfile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    phone = models.CharField(max_length=20)
    # فیلدهای اضافی دلخواه:
    # image = models.ImageField(upload_to='profiles/', blank=True, null=True)

    def __str__(self):
        return self.user.get_full_name() or self.user.username

class Address(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='addresses')
    title = models.CharField(max_length=100, help_text="مثلاً: خانه، محل کار")
    street = models.CharField(max_length=255)
    city = models.CharField(max_length=100)
    postal_code = models.CharField(max_length=20)
    country = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.title} - {self.postal_code}"
