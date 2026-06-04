"""
api/urls.py
All REST API URL patterns under /api/
"""
from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView, SpectacularRedocView

from .views import (
    # Auth
    RegisterView, LogoutView, ProfileView,
    # Categories
    CategoryListCreateView, CategoryDetailView,
    # Products
    ProductListCreateView, ProductDetailView,
    # Cart
    CartDetailView, CartAddView, CartUpdateView, CartRemoveView, CartClearView,
    # Orders
    CheckoutView, CreatePaymentIntentView, PaymentConfirmView,
    OrderListView, OrderDetailView,
    AdminOrderListView, AdminOrderUpdateView,
)

app_name = 'api'

urlpatterns = [

    # ── Auth ────────────────────────────────────────────────────────────────
    path('auth/register/',      RegisterView.as_view(),          name='auth-register'),
    path('auth/login/',         TokenObtainPairView.as_view(),   name='auth-login'),
    path('auth/logout/',        LogoutView.as_view(),            name='auth-logout'),
    path('auth/token/refresh/', TokenRefreshView.as_view(),      name='auth-token-refresh'),
    path('auth/profile/',       ProfileView.as_view(),           name='auth-profile'),

    # ── Categories ──────────────────────────────────────────────────────────
    path('categories/',         CategoryListCreateView.as_view(), name='category-list'),
    path('categories/<slug:slug>/', CategoryDetailView.as_view(), name='category-detail'),

    # ── Products ────────────────────────────────────────────────────────────
    path('products/',              ProductListCreateView.as_view(), name='product-list'),
    path('products/<slug:slug>/',  ProductDetailView.as_view(),     name='product-detail'),

    # ── Cart ────────────────────────────────────────────────────────────────
    path('cart/',                       CartDetailView.as_view(),              name='cart-detail'),
    path('cart/add/',                   CartAddView.as_view(),                 name='cart-add'),
    path('cart/update/<int:product_id>/', CartUpdateView.as_view(),            name='cart-update'),
    path('cart/remove/<int:product_id>/', CartRemoveView.as_view(),            name='cart-remove'),
    path('cart/clear/',                 CartClearView.as_view(),               name='cart-clear'),

    # ── Orders ──────────────────────────────────────────────────────────────
    path('orders/',                         OrderListView.as_view(),            name='order-list'),
    path('orders/checkout/',                CheckoutView.as_view(),             name='order-checkout'),
    path('orders/payment/intent/',          CreatePaymentIntentView.as_view(),  name='payment-intent'),
    path('orders/payment/confirm/',         PaymentConfirmView.as_view(),       name='payment-confirm'),
    path('orders/<str:order_number>/',      OrderDetailView.as_view(),          name='order-detail'),

    # ── Admin Orders ────────────────────────────────────────────────────────
    path('admin/orders/',              AdminOrderListView.as_view(),   name='admin-order-list'),
    path('admin/orders/<int:pk>/',     AdminOrderUpdateView.as_view(), name='admin-order-update'),

    # ── OpenAPI / Swagger Docs ──────────────────────────────────────────────
    path('schema/',          SpectacularAPIView.as_view(),      name='schema'),
    path('docs/',            SpectacularSwaggerView.as_view(url_name='api:schema'), name='swagger-ui'),
    path('docs/redoc/',      SpectacularRedocView.as_view(url_name='api:schema'),   name='redoc'),
]
