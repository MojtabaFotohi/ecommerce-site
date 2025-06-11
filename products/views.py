from django.shortcuts import render, get_object_or_404
from django.db.models import Q
from .models import Product, Category
from .forms import ProductFilterForm

def product_list(request):
    form = ProductFilterForm(request.GET or None)
    qs = Product.objects.select_related('category').all()

    # فیلتر بر اساس دسته
    category_slug = request.GET.get('category')
    if category_slug:
        qs = qs.filter(category__slug=category_slug)

    # جست‌وجو
    if form.is_valid() and form.cleaned_data['q']:
        qs = qs.filter(
            Q(title__icontains=form.cleaned_data['q']) |
            Q(short_description__icontains=form.cleaned_data['q'])
        )

    # مرتب‌سازی
    sort = request.GET.get('sort')
    if sort == 'price_asc':
        qs = qs.order_by('price')
    elif sort == 'price_desc':
        qs = qs.order_by('-price')

    # فیلتر برند — در اینجا برند همان دسته‌ی سطح اول فرض شده
    brands = Category.objects.filter(parent__isnull=True)

    context = {
        'products': qs,
        'form': form,
        'brands': brands,
    }
    return render(request, 'products/product_list.html', context)


def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug)
    # نمایش محصولات مرتبط در همان دسته (حداکثر 8 مورد)
    related = Product.objects.filter(category=product.category).exclude(pk=product.pk)[:8]
    context = {
        'product': product,
        'related': related,
    }
    return render(request, 'products/product_detail.html', context)
