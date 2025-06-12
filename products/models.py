from django.db import models
from django.urls import reverse

# -----------------------------
# دسته‌بندی‌ها
# -----------------------------
class Category(models.Model):
    name = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    parent = models.ForeignKey(
        'self',
        on_delete=models.CASCADE,
        related_name='children',
        blank=True,
        null=True
    )
    image = models.ImageField(
        upload_to='products/categories_images',
        blank=True,
        null=True
    )
    description = models.TextField(blank=True)

    class Meta:
        verbose_name_plural = "دسته‌بندی‌ها"

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('products:product_list') + f'?category={self.slug}'


# -----------------------------
# محصولات
# -----------------------------
class Product(models.Model):
    categories = models.ManyToManyField(
        Category,
        related_name='products',
        verbose_name="دسته‌بندی‌ها"
    )
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    sku = models.CharField("کد محصول", max_length=100, unique=True)
    short_description = models.CharField(max_length=255)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(
        upload_to='products/product_images',
        blank=True,
        null=True  # ⬅️ برای راحتی وارد کردن از CSV بدون نیاز به عکس
    )
    stock = models.PositiveIntegerField(default=0)

    # 🆕 تاریخ ایجاد و ویرایش
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('products:product_detail', args=[self.slug])

    @property
    def is_in_stock(self):
        return self.stock > 0
