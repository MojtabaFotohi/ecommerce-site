# products/views.py

from django.shortcuts import render, get_object_or_404
from django.db.models import Q
from .models import Product, Category
from .forms import ProductFilterForm

def product_list(request):
    form = ProductFilterForm(request.GET or None)
    qs = Product.objects.prefetch_related('categories').all()

    # فیلتر بر اساس دسته (پارامتر category=slug در URL)
    category_slug = request.GET.get('category')
    if category_slug:
        qs = qs.filter(categories__slug=category_slug)

    # جست‌وجو
    if form.is_valid() and form.cleaned_data.get('q'):
        q = form.cleaned_data['q']
        qs = qs.filter(
            Q(title__icontains=q) |
            Q(short_description__icontains=q)
        )

    # مرتب‌سازی
    sort = request.GET.get('sort')
    if sort == 'price_asc':
        qs = qs.order_by('price')
    elif sort == 'price_desc':
        qs = qs.order_by('-price')

    # برندها = دسته‌های سطح اول
    brands = Category.objects.filter(parent__isnull=True)

    context = {
        'products': qs.distinct(),
        'form': form,
        'brands': brands,
    }
    return render(request, 'products/product_list.html', context)


def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug)
    # نمایش محصولات مرتبط: هر محصولی که در هر یک از دسته‌های این محصول باشد
    related = (
        Product.objects
        .prefetch_related('categories')
        .filter(categories__in=product.categories.all())
        .exclude(pk=product.pk)
        .distinct()[:8]
    )

    context = {
        'product': product,
        'related': related,
    }
    return render(request, 'products/product_detail.html', context)
