from django.urls import path
from . import views

app_name = 'orders'

urlpatterns = [
    path('checkout/', views.checkout, name='checkout'),
    path('payment/', views.payment, name='payment'),
    path('payment/success/', views.payment_success, name='payment_success'),
    path('order/<str:order_number>/', views.order_detail, name='order_detail'),
    path('webhook/stripe/', views.stripe_webhook, name='stripe_webhook'),
]
