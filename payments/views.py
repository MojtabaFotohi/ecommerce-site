from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from orders.models import Order
from cart.cart import Cart
from accounts.models import Address

@login_required
def checkout(request):
    cart = Cart(request)
    user = request.user
    addresses = Address.objects.filter(user=user)

    if not cart:
        messages.warning(request, 'سبد خرید شما خالی است.')
        return redirect('products:product_list')

    if request.method == 'POST':
        address_id = request.POST.get('address')
        if not address_id:
            messages.error(request, 'لطفا یک آدرس را انتخاب کنید.')
            return render(request, 'payment/checkout.html', {
                'cart': cart,
                'addresses': addresses,
                'error': 'لطفا یک آدرس را انتخاب کنید.'
            })
        address = get_object_or_404(Address, id=address_id, user=user)

        # ساخت سفارش جدید
        order = Order.objects.create(user=user)
        for item in cart:
            order.items.create(
                product=item['product'],
                price=item['price'],
                quantity=item['quantity']
            )

        messages.success(request, 'سفارش شما با موفقیت ثبت شد.')
        return redirect('payment:process', order_id=order.id)

    return render(request, 'payment/checkout.html', {
        'cart': cart,
        'addresses': addresses,
    })

@login_required
def payment_process(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)
    cart = Cart(request)

    context = {
        'order': order,
        'cart': cart,
    }
    return render(request, 'payment/payment_process.html', context)

@login_required
def payment_done(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)
    order.paid = True
    order.save()

    cart = Cart(request)
    cart.clear()

    messages.success(request, 'پرداخت با موفقیت انجام شد.')
    return render(request, 'payment/payment_success.html', {'order': order})