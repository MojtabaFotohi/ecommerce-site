from django.contrib import admin
from .models import Category, Product

# پشتیبانی از import/export
from import_export.admin import ImportExportModelAdmin
from import_export import resources, fields
from import_export.widgets import ManyToManyWidget, Widget, IntegerWidget

# =============================
# یک Widget ساده برای حذف کاما‌ها
# =============================
class CommaSeparatedDecimalWidget(Widget):
    """
    یک Widget که همه‌ی کاماها را از ورودی حذف می‌کند
    و سپس آن را به Decimal تبدیل می‌کند.
    """
    def clean(self, value, row=None, *args, **kwargs):
        if value is None:
            return None
        # حذف همه‌ی ویرگول‌ها و فاصله‌های طرح‌واره فارسی/لاتین
        normalized = value.replace(',', '').replace('٬', '').strip()
        return normalized  # import-export خودش تبدیل به Decimal می‌کند


# -----------------------------
# Category Admin
# -----------------------------
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'parent')
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ('name',)
    list_filter = ('parent',)


# -----------------------------
# Product Resource (برای import/export)
# -----------------------------
class ProductResource(resources.ModelResource):
    # دسته‌ها را با جداکننده‌ی ; از روی slug می‌خوانیم
    categories = fields.Field(
        column_name='categories',
        attribute='categories',
        widget=ManyToManyWidget(Category, field='slug', separator=';')
    )
    # price را با Widget مخصوص کاما حذف‌کن بخوان
    price = fields.Field(
        column_name='price',
        attribute='price',
        widget=CommaSeparatedDecimalWidget()
    )
    # stock هم اگر خواستید می‌توانید با IntegerWidget بخوانید:
    stock = fields.Field(
        column_name='stock',
        attribute='stock',
        widget=IntegerWidget()
    )

    class Meta:
        model = Product
        # شناسایی رکوردها بر مبنای slug به‌جای id
        import_id_fields = ('slug',)
        # فقط این فیلدها ایمپورت/اکسپورت شوند
        fields = (
            'title',
            'slug',
            'sku',
            'short_description',
            'description',
            'price',
            'stock',
            'categories',
        )


# -----------------------------
# Product Admin
# -----------------------------
@admin.register(Product)
class ProductAdmin(ImportExportModelAdmin):
    resource_class = ProductResource

    list_display = ['title','id', 'sku', 'price', 'stock']
    prepopulated_fields = {'slug': ('title',)}
    search_fields = ['title', 'sku']
    list_filter = ['categories']
    filter_horizontal = ['categories']
