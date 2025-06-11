from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),

    # accounts app
    path('accounts/', include('accounts.urls')),
    path('login/', auth_views.LoginView.as_view(template_name='accounts/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),

    # products app
    path('products/', include('products.urls')),

    # blog app
    path('blog/', include('blog.urls')),

    # order app
    path('orders/', include('orders.urls')),  # توجه: طبق قبل اسم اپ order بود نه orders

    # cart app
    path('cart/', include('cart.urls')),

    # payment app (که checkout هم در آن ادغام است)
    path('payments/', include('payments.urls')),

    # pages app (home, about, contact)
    path('', include('pages.urls')),
]

# media files serving in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
