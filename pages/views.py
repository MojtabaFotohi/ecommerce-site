from django.shortcuts import render, redirect
from products.models import Product, Category
from blog.models import Post
from .forms import ContactForm

def home_view(request):
    categories = Category.objects.all()
    products = Product.objects.order_by('?')[:8]
    posts = Post.objects.order_by('?')[:3]

    context = {
        'categories': categories,
        'products': products,
        'posts': posts,
    }
    return render(request, 'pages/home.html', context)


def about_view(request):
    return render(request, 'pages/about.html')


def contact_view(request):
    form = ContactForm()
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('pages:contact')

    return render(request, 'pages/contact.html', {'form': form})
