from django.urls import path
from . import views

app_name = 'payment'

urlpatterns = [
    path('checkout/', views.checkout, name='checkout'),
    path('process/<int:order_id>/', views.payment_process, name='process'),
    path('done/<int:order_id>/', views.payment_done, name='done'),
]