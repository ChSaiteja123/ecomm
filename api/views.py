"""
api/views.py
All DRF API views for the ShopHub e-commerce platform.

Endpoints overview:
  Auth
    POST   /api/auth/register/          Register new user → returns JWT pair
    POST   /api/auth/login/             Obtain JWT pair
    POST   /api/auth/logout/            Blacklist refresh token
    POST   /api/auth/token/refresh/     Refresh access token
    GET    /api/auth/profile/           Get current user
    PUT    /api/auth/profile/           Update current user

  Products
    GET    /api/products/               List + search + filter
    GET    /api/products/<slug>/        Product detail
    POST   /api/products/               Create (admin only)
    PUT    /api/products/<slug>/        Full update (admin only)
    PATCH  /api/products/<slug>/        Partial update (admin only)
    DELETE /api/products/<slug>/        Delete (admin only)

  Categories
    GET    /api/categories/             List all
    GET    /api/categories/<slug>/      Detail + products
    POST   /api/categories/             Create (admin only)
    PUT    /api/categories/<slug>/      Update (admin only)
    DELETE /api/categories/<slug>/      Delete (admin only)

  Cart
    GET    /api/cart/                   View current cart
    POST   /api/cart/add/               Add item
    PATCH  /api/cart/update/<id>/       Update quantity
    DELETE /api/cart/remove/<id>/       Remove item
    DELETE /api/cart/clear/             Clear entire cart

  Orders
    POST   /api/orders/checkout/        Create order from cart
    POST   /api/orders/payment/confirm/ Confirm Stripe payment
    GET    /api/orders/                 List own orders
    GET    /api/orders/<order_number>/  Order detail
    GET    /api/orders/admin/           All orders (admin)
    PATCH  /api/orders/admin/<id>/      Update status (admin)
"""
import uuid
import stripe
from decimal import Decimal

from django.conf import settings
from django.contrib.auth.models import User
from django.db.models import Q
from django.shortcuts import get_object_or_404

from rest_framework import generics, status, filters
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny, IsAuthenticated, IsAdminUser
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.exceptions import TokenError

from drf_spectacular.utils import (
    extend_schema, extend_schema_view, OpenApiParameter, OpenApiExample
)
from drf_spectacular.types import OpenApiTypes

from store.models import Category, Product
from orders.models import Order, OrderItem
from cart.cart import Cart
from .serializers import (
    RegisterSerializer, UserSerializer, UserUpdateSerializer,
    CategorySerializer,
    ProductListSerializer, ProductDetailSerializer,
    CartSerializer, CartItemSerializer, CartAddSerializer, CartUpdateSerializer,
    OrderSerializer, CheckoutSerializer, PaymentConfirmSerializer,
)
from .permissions import IsOwnerOrAdmin, IsAdminOrReadOnly


# ─────────────────────────────────────────────────────────────────────────────
# Helper
# ─────────────────────────────────────────────────────────────────────────────

def _cart_response_data(cart, request):
    """Build a dict representation of the Cart object for serialization."""
    items = []
    for item in cart:
        product = item['product']
        items.append({
            'product_id':   product.id,
            'product_name': product.name,
            'product_slug': product.slug,
            'image':        request.build_absolute_uri(product.image.url) if product.image else None,
            'price':        item['price'],
            'quantity':     item['quantity'],
            'total_price':  item['total_price'],
        })
    return {
        'items':       items,
        'total_items': len(cart),
        'total_price': cart.get_total_price(),
    }


# ═════════════════════════════════════════════════════════════════════════════
# AUTH VIEWS
# ═════════════════════════════════════════════════════════════════════════════

@extend_schema(tags=['Auth'], summary='Register a new user')
class RegisterView(generics.CreateAPIView):
    queryset           = User.objects.all()
    serializer_class   = RegisterSerializer
    permission_classes = [AllowAny]

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()

        refresh = RefreshToken.for_user(user)
        return Response({
            'user':    UserSerializer(user, context={'request': request}).data,
            'tokens': {
                'access':  str(refresh.access_token),
                'refresh': str(refresh),
            },
            'message': 'Registration successful.',
        }, status=status.HTTP_201_CREATED)


@extend_schema(tags=['Auth'], summary='Logout — blacklist the refresh token')
class LogoutView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        try:
            token = RefreshToken(request.data.get('refresh'))
            token.blacklist()
            return Response({'message': 'Logged out successfully.'}, status=status.HTTP_200_OK)
        except TokenError as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)


@extend_schema(tags=['Auth'], summary='Get / update current user profile')
class ProfileView(generics.RetrieveUpdateAPIView):
    permission_classes = [IsAuthenticated]

    def get_serializer_class(self):
        if self.request.method in ('PUT', 'PATCH'):
            return UserUpdateSerializer
        return UserSerializer

    def get_object(self):
        return self.request.user


# ═════════════════════════════════════════════════════════════════════════════
# CATEGORY VIEWS
# ═════════════════════════════════════════════════════════════════════════════

@extend_schema_view(
    list=extend_schema(tags=['Categories'], summary='List all categories'),
    create=extend_schema(tags=['Categories'], summary='Create a category (admin)'),
)
class CategoryListCreateView(generics.ListCreateAPIView):
    queryset           = Category.objects.all()
    serializer_class   = CategorySerializer
    permission_classes = [IsAdminOrReadOnly]
    filter_backends    = [filters.SearchFilter, filters.OrderingFilter]
    search_fields      = ['name', 'description']
    ordering_fields    = ['name', 'created_at']
    ordering           = ['name']


@extend_schema_view(
    retrieve=extend_schema(tags=['Categories'], summary='Category detail + its products'),
    update=extend_schema(tags=['Categories'],   summary='Update a category (admin)'),
    partial_update=extend_schema(tags=['Categories'], summary='Partial update (admin)'),
    destroy=extend_schema(tags=['Categories'],  summary='Delete a category (admin)'),
)
class CategoryDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset           = Category.objects.all()
    serializer_class   = CategorySerializer
    permission_classes = [IsAdminOrReadOnly]
    lookup_field       = 'slug'

    def retrieve(self, request, *args, **kwargs):
        category = self.get_object()
        cat_data = CategorySerializer(category, context={'request': request}).data

        products = Product.objects.filter(category=category, available=True)
        # simple pagination — respect ?page_size
        page = self.paginate_queryset(products)
        if page is not None:
            products_data = ProductListSerializer(page, many=True, context={'request': request}).data
            cat_data['products'] = self.get_paginated_response(products_data).data
        else:
            cat_data['products'] = ProductListSerializer(products, many=True, context={'request': request}).data

        return Response(cat_data)


# ═════════════════════════════════════════════════════════════════════════════
# PRODUCT VIEWS
# ═════════════════════════════════════════════════════════════════════════════

@extend_schema_view(
    list=extend_schema(
        tags=['Products'],
        summary='List products (search, filter, sort)',
        parameters=[
            OpenApiParameter('q',        OpenApiTypes.STR,  description='Search by name or description'),
            OpenApiParameter('category', OpenApiTypes.STR,  description='Filter by category slug'),
            OpenApiParameter('featured', OpenApiTypes.BOOL, description='Filter featured products'),
            OpenApiParameter('min_price',OpenApiTypes.NUMBER, description='Minimum price'),
            OpenApiParameter('max_price',OpenApiTypes.NUMBER, description='Maximum price'),
            OpenApiParameter('ordering', OpenApiTypes.STR,
                description='Sort field: price, -price, name, -name, created_at, -created_at'),
        ]
    ),
    create=extend_schema(tags=['Products'], summary='Create product (admin)'),
)
class ProductListCreateView(generics.ListCreateAPIView):
    permission_classes = [IsAdminOrReadOnly]
    filter_backends    = [filters.SearchFilter, filters.OrderingFilter]
    search_fields      = ['name', 'description', 'category__name']
    ordering_fields    = ['price', 'name', 'created_at', 'stock']
    ordering           = ['-created_at']

    def get_serializer_class(self):
        if self.request.method == 'POST':
            return ProductDetailSerializer
        return ProductListSerializer

    def get_queryset(self):
        qs = Product.objects.filter(available=True).select_related('category')

        q = self.request.query_params.get('q')
        if q:
            qs = qs.filter(Q(name__icontains=q) | Q(description__icontains=q))

        category_slug = self.request.query_params.get('category')
        if category_slug:
            qs = qs.filter(category__slug=category_slug)

        featured = self.request.query_params.get('featured')
        if featured in ('true', '1'):
            qs = qs.filter(featured=True)

        min_price = self.request.query_params.get('min_price')
        if min_price:
            qs = qs.filter(price__gte=Decimal(min_price))

        max_price = self.request.query_params.get('max_price')
        if max_price:
            qs = qs.filter(price__lte=Decimal(max_price))

        return qs


@extend_schema_view(
    retrieve=extend_schema(tags=['Products'],      summary='Product detail'),
    update=extend_schema(tags=['Products'],         summary='Full update (admin)'),
    partial_update=extend_schema(tags=['Products'], summary='Partial update (admin)'),
    destroy=extend_schema(tags=['Products'],        summary='Delete product (admin)'),
)
class ProductDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset           = Product.objects.select_related('category').prefetch_related('images')
    serializer_class   = ProductDetailSerializer
    permission_classes = [IsAdminOrReadOnly]
    lookup_field       = 'slug'


# ═════════════════════════════════════════════════════════════════════════════
# CART VIEWS
# ═════════════════════════════════════════════════════════════════════════════

@extend_schema(tags=['Cart'], summary='View current session cart')
class CartDetailView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        cart = Cart(request)
        return Response(_cart_response_data(cart, request))


@extend_schema(
    tags=['Cart'], summary='Add a product to cart',
    request=CartAddSerializer,
)
class CartAddView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = CartAddSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        product_id = serializer.validated_data['product_id']
        quantity   = serializer.validated_data['quantity']
        override   = serializer.validated_data['override']

        product = get_object_or_404(Product, id=product_id, available=True)

        if product.stock < quantity:
            return Response(
                {'error': f'Only {product.stock} unit(s) in stock.'},
                status=status.HTTP_400_BAD_REQUEST,
            )

        cart = Cart(request)
        cart.add(product=product, quantity=quantity, override_quantity=override)

        return Response({
            'message': f'"{product.name}" added to cart.',
            'cart':    _cart_response_data(cart, request),
        }, status=status.HTTP_200_OK)


@extend_schema(
    tags=['Cart'], summary='Update item quantity (0 = remove)',
    request=CartUpdateSerializer,
)
class CartUpdateView(APIView):
    permission_classes = [AllowAny]

    def patch(self, request, product_id):
        serializer = CartUpdateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        quantity = serializer.validated_data['quantity']
        product  = get_object_or_404(Product, id=product_id)
        cart     = Cart(request)

        if quantity == 0:
            cart.remove(product)
            msg = f'"{product.name}" removed from cart.'
        else:
            if product.stock < quantity:
                return Response(
                    {'error': f'Only {product.stock} unit(s) in stock.'},
                    status=status.HTTP_400_BAD_REQUEST,
                )
            cart.update_quantity(product, quantity)
            msg = 'Cart updated.'

        return Response({
            'message': msg,
            'cart':    _cart_response_data(cart, request),
        })


@extend_schema(tags=['Cart'], summary='Remove an item from cart')
class CartRemoveView(APIView):
    permission_classes = [AllowAny]

    def delete(self, request, product_id):
        product = get_object_or_404(Product, id=product_id)
        cart    = Cart(request)
        cart.remove(product)
        return Response({
            'message': f'"{product.name}" removed from cart.',
            'cart':    _cart_response_data(cart, request),
        })


@extend_schema(tags=['Cart'], summary='Clear the entire cart')
class CartClearView(APIView):
    permission_classes = [AllowAny]

    def delete(self, request):
        cart = Cart(request)
        cart.clear()
        return Response({'message': 'Cart cleared.', 'cart': {'items': [], 'total_items': 0, 'total_price': '0.00'}})


# ═════════════════════════════════════════════════════════════════════════════
# ORDER VIEWS
# ═════════════════════════════════════════════════════════════════════════════

@extend_schema(
    tags=['Orders'], summary='Place order from session cart',
    request=CheckoutSerializer,
)
class CheckoutView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        cart = Cart(request)
        if len(cart) == 0:
            return Response({'error': 'Cart is empty.'}, status=status.HTTP_400_BAD_REQUEST)

        serializer = CheckoutSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data

        order = Order.objects.create(
            user         = request.user,
            order_number = uuid.uuid4().hex[:12].upper(),
            total_amount = cart.get_total_price(),
            **data,
        )

        for item in cart:
            OrderItem.objects.create(
                order    = order,
                product  = item['product'],
                price    = item['price'],
                quantity = item['quantity'],
            )

        # Store order id in session (kept for web checkout flow compatibility)
        request.session['order_id'] = order.id

        return Response({
            'message':      'Order created. Proceed to payment.',
            'order_number': order.order_number,
            'total_amount': str(order.total_amount),
            'order':        OrderSerializer(order, context={'request': request}).data,
        }, status=status.HTTP_201_CREATED)


@extend_schema(
    tags=['Orders'], summary='Confirm Stripe payment for the pending order',
    request=PaymentConfirmSerializer,
)
class PaymentConfirmView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = PaymentConfirmSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        order_id = request.session.get('order_id')
        if not order_id:
            return Response({'error': 'No pending order found in session.'}, status=status.HTTP_400_BAD_REQUEST)

        order = get_object_or_404(Order, id=order_id, user=request.user)

        payment_intent_id = serializer.validated_data['payment_intent_id']
        stripe.api_key = settings.STRIPE_SECRET_KEY

        try:
            intent = stripe.PaymentIntent.retrieve(payment_intent_id)
        except stripe.error.StripeError as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)

        if intent.status == 'succeeded':
            order.payment_status         = 'completed'
            order.status                 = 'processing'
            order.stripe_payment_intent  = payment_intent_id
            order.save()

            # Clear session cart
            cart = Cart(request)
            cart.clear()
            if 'order_id' in request.session:
                del request.session['order_id']

            return Response({
                'message': 'Payment confirmed. Order is being processed.',
                'order':   OrderSerializer(order, context={'request': request}).data,
            })

        return Response(
            {'error': f'Payment not completed. Stripe status: {intent.status}'},
            status=status.HTTP_400_BAD_REQUEST,
        )


@extend_schema(tags=['Orders'], summary='Create Stripe Payment Intent for an order')
class CreatePaymentIntentView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        order_id = request.session.get('order_id')
        if not order_id:
            return Response({'error': 'No pending order found in session.'}, status=status.HTTP_400_BAD_REQUEST)

        order      = get_object_or_404(Order, id=order_id, user=request.user)
        stripe.api_key = settings.STRIPE_SECRET_KEY

        try:
            intent = stripe.PaymentIntent.create(
                amount   = int(order.total_amount * 100),
                currency = 'usd',
                metadata = {'order_id': order.id, 'order_number': order.order_number},
            )
            order.stripe_payment_intent = intent.id
            order.save(update_fields=['stripe_payment_intent'])

            return Response({
                'client_secret':   intent.client_secret,
                'stripe_pk':       settings.STRIPE_PUBLIC_KEY,
                'order_number':    order.order_number,
                'total_amount':    str(order.total_amount),
            })
        except stripe.error.StripeError as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)


@extend_schema(tags=['Orders'], summary='List current user\'s orders')
class OrderListView(generics.ListAPIView):
    serializer_class   = OrderSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return (
            Order.objects
            .filter(user=self.request.user)
            .prefetch_related('items__product')
            .order_by('-created_at')
        )


@extend_schema(tags=['Orders'], summary='Order detail (owner or admin)')
class OrderDetailView(generics.RetrieveAPIView):
    serializer_class   = OrderSerializer
    permission_classes = [IsAuthenticated, IsOwnerOrAdmin]
    lookup_field       = 'order_number'

    def get_queryset(self):
        return Order.objects.prefetch_related('items__product').all()


# ─── Admin-only order endpoints ───────────────────────────────────────────────

@extend_schema(tags=['Orders'], summary='[Admin] List all orders')
class AdminOrderListView(generics.ListAPIView):
    serializer_class   = OrderSerializer
    permission_classes = [IsAdminUser]
    filter_backends    = [filters.SearchFilter, filters.OrderingFilter]
    search_fields      = ['order_number', 'email', 'first_name', 'last_name', 'user__username']
    ordering_fields    = ['created_at', 'total_amount', 'status']
    ordering           = ['-created_at']

    def get_queryset(self):
        qs = Order.objects.prefetch_related('items__product').select_related('user')

        status_filter = self.request.query_params.get('status')
        if status_filter:
            qs = qs.filter(status=status_filter)

        payment = self.request.query_params.get('payment_status')
        if payment:
            qs = qs.filter(payment_status=payment)

        return qs


@extend_schema(
    tags=['Orders'], summary='[Admin] Update order status',
    request=OrderSerializer,
)
class AdminOrderUpdateView(generics.UpdateAPIView):
    queryset           = Order.objects.all()
    serializer_class   = OrderSerializer
    permission_classes = [IsAdminUser]
    http_method_names  = ['patch']

    def partial_update(self, request, *args, **kwargs):
        order = self.get_object()
        allowed = ['status', 'payment_status']
        data    = {k: v for k, v in request.data.items() if k in allowed}
        for field, value in data.items():
            setattr(order, field, value)
        order.save(update_fields=list(data.keys()) or None)
        return Response(OrderSerializer(order, context={'request': request}).data)
