from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from django.contrib import messages
from django.views.decorators.http import require_POST
from django.contrib.auth.decorators import login_required
from products.models import Product
from .cart import Cart
from .forms import CartAddProductForm

@login_required
@require_POST
def cart_add(request, product_id):
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    form = CartAddProductForm(request.POST)
    if form.is_valid():
        cd = form.cleaned_data
        cart.add(product=product, quantity=cd['quantity'], override_quantity=cd['override'])
        if request.headers.get('x-requested-with') == 'XMLHttpRequest':
            return JsonResponse({'status': 'success', 'message': f'محصول "{product.title}" با موفقیت به سبد خرید اضافه شد.'})
        else:
            messages.success(request, f'محصول "{product.title}" با موفقیت به سبد خرید اضافه شد.')
            return redirect('http://127.0.0.1:8000/cart/')
    else:
        if request.headers.get('x-requested-with') == 'XMLHttpRequest':
            return JsonResponse({'status': 'error', 'message': 'خطایی در افزودن محصول به سبد خرید رخ داد.'}, status=400)
        else:
            messages.error(request, 'خطایی در افزودن محصول به سبد خرید رخ داد.')
            return redirect('products:product_detail', pk=product_id)

@login_required
def cart_remove(request, product_id):
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    cart.remove(product)
    messages.success(request, f'محصول "{product.title}" از سبد خرید حذف شد.')
    return redirect('http://127.0.0.1:8000/cart/')

@login_required
def cart_detail(request):
    cart = Cart(request)
    for item in cart:
        item['update_quantity_form'] = CartAddProductForm(initial={
            'quantity': item['quantity'],
            'override': True
        })
    return render(request, 'cart/cart_detail.html', {'cart': cart})