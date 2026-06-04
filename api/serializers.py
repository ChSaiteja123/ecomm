"""
api/serializers.py
All DRF serializers for the ShopHub API.
"""
from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password
from rest_framework import serializers
from store.models import Category, Product, ProductImage
from orders.models import Order, OrderItem


# ─── Auth ─────────────────────────────────────────────────────────────────────

class RegisterSerializer(serializers.ModelSerializer):
    """User registration — creates a new User and returns tokens."""
    password  = serializers.CharField(write_only=True, required=True, validators=[validate_password])
    password2 = serializers.CharField(write_only=True, required=True, label='Confirm password')

    class Meta:
        model  = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name', 'password', 'password2']

    def validate(self, attrs):
        if attrs['password'] != attrs['password2']:
            raise serializers.ValidationError({'password': 'Passwords do not match.'})
        if User.objects.filter(email=attrs['email']).exists():
            raise serializers.ValidationError({'email': 'Email is already registered.'})
        return attrs

    def create(self, validated_data):
        validated_data.pop('password2')
        return User.objects.create_user(**validated_data)


class UserSerializer(serializers.ModelSerializer):
    """Read-only representation of the authenticated user."""
    class Meta:
        model  = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name', 'date_joined', 'is_staff']
        read_only_fields = fields


class UserUpdateSerializer(serializers.ModelSerializer):
    """Allow the user to update their own profile fields."""
    class Meta:
        model  = User
        fields = ['first_name', 'last_name', 'email']

    def validate_email(self, value):
        user = self.context['request'].user
        if User.objects.filter(email=value).exclude(pk=user.pk).exists():
            raise serializers.ValidationError('Email is already in use.')
        return value


# ─── Store ────────────────────────────────────────────────────────────────────

class CategorySerializer(serializers.ModelSerializer):
    product_count = serializers.IntegerField(source='products.count', read_only=True)

    class Meta:
        model  = Category
        fields = ['id', 'name', 'slug', 'description', 'image', 'product_count', 'created_at']


class ProductImageSerializer(serializers.ModelSerializer):
    class Meta:
        model  = ProductImage
        fields = ['id', 'image', 'alt_text']


class ProductListSerializer(serializers.ModelSerializer):
    """Lightweight serializer used for list endpoints."""
    category_name      = serializers.CharField(source='category.name', read_only=True)
    effective_price    = serializers.DecimalField(source='get_price', max_digits=10, decimal_places=2, read_only=True)
    discount_pct       = serializers.IntegerField(source='get_discount_percentage', read_only=True)
    is_in_stock        = serializers.BooleanField(read_only=True)

    class Meta:
        model  = Product
        fields = [
            'id', 'name', 'slug', 'category', 'category_name',
            'image', 'price', 'discount_price', 'effective_price',
            'discount_pct', 'stock', 'is_in_stock', 'available',
            'featured', 'created_at',
        ]


class ProductDetailSerializer(serializers.ModelSerializer):
    """Full serializer used for retrieve / create / update."""
    category        = CategorySerializer(read_only=True)
    category_id     = serializers.PrimaryKeyRelatedField(
        queryset=Category.objects.all(), source='category', write_only=True
    )
    images          = ProductImageSerializer(many=True, read_only=True)
    effective_price = serializers.DecimalField(source='get_price', max_digits=10, decimal_places=2, read_only=True)
    discount_pct    = serializers.IntegerField(source='get_discount_percentage', read_only=True)
    is_in_stock     = serializers.BooleanField(read_only=True)

    class Meta:
        model  = Product
        fields = [
            'id', 'name', 'slug', 'description',
            'category', 'category_id', 'images',
            'image', 'price', 'discount_price',
            'effective_price', 'discount_pct',
            'stock', 'is_in_stock', 'available', 'featured',
            'created_at', 'updated_at',
        ]
        read_only_fields = ['slug', 'created_at', 'updated_at']


# ─── Cart ─────────────────────────────────────────────────────────────────────

class CartItemSerializer(serializers.Serializer):
    """Represents a single line in the session cart."""
    product_id   = serializers.IntegerField()
    product_name = serializers.CharField()
    product_slug = serializers.CharField()
    image        = serializers.SerializerMethodField()
    price        = serializers.DecimalField(max_digits=10, decimal_places=2)
    quantity     = serializers.IntegerField()
    total_price  = serializers.DecimalField(max_digits=10, decimal_places=2)

    def get_image(self, obj):
        request = self.context.get('request')
        product = obj.get('product')
        if product and product.image and request:
            return request.build_absolute_uri(product.image.url)
        return None


class CartSerializer(serializers.Serializer):
    """Full cart representation."""
    items       = CartItemSerializer(many=True)
    total_items = serializers.IntegerField()
    total_price = serializers.DecimalField(max_digits=10, decimal_places=2)


class CartAddSerializer(serializers.Serializer):
    product_id = serializers.IntegerField(min_value=1)
    quantity   = serializers.IntegerField(min_value=1, max_value=100, default=1)
    override   = serializers.BooleanField(default=False, help_text='If true, replace quantity instead of adding.')


class CartUpdateSerializer(serializers.Serializer):
    quantity = serializers.IntegerField(min_value=0, max_value=100)


# ─── Orders ───────────────────────────────────────────────────────────────────

class OrderItemSerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(source='product.name', read_only=True)
    product_slug = serializers.CharField(source='product.slug', read_only=True)
    subtotal     = serializers.DecimalField(source='get_cost', max_digits=10, decimal_places=2, read_only=True)

    class Meta:
        model  = OrderItem
        fields = ['id', 'product', 'product_name', 'product_slug', 'price', 'quantity', 'subtotal']
        read_only_fields = ['price', 'subtotal']


class OrderSerializer(serializers.ModelSerializer):
    """Full order detail serializer (read)."""
    items        = OrderItemSerializer(many=True, read_only=True)
    status_label = serializers.CharField(source='get_status_display',         read_only=True)
    pay_label    = serializers.CharField(source='get_payment_status_display',  read_only=True)
    user_name    = serializers.CharField(source='user.username',               read_only=True)

    class Meta:
        model  = Order
        fields = [
            'id', 'order_number', 'user', 'user_name',
            'first_name', 'last_name', 'email', 'phone',
            'address', 'city', 'state', 'zip_code', 'country',
            'items', 'total_amount',
            'status', 'status_label',
            'payment_status', 'pay_label', 'payment_method',
            'stripe_payment_intent',
            'created_at', 'updated_at',
        ]
        read_only_fields = [
            'id', 'order_number', 'user', 'user_name',
            'total_amount', 'status', 'payment_status',
            'stripe_payment_intent', 'created_at', 'updated_at',
        ]


class CheckoutSerializer(serializers.Serializer):
    """
    Validates the shipping address submitted during checkout.
    The actual order is created from the session cart in the view.
    """
    first_name = serializers.CharField(max_length=100)
    last_name  = serializers.CharField(max_length=100)
    email      = serializers.EmailField()
    phone      = serializers.CharField(max_length=20)
    address    = serializers.CharField(max_length=250)
    city       = serializers.CharField(max_length=100)
    state      = serializers.CharField(max_length=100)
    zip_code   = serializers.CharField(max_length=20)
    country    = serializers.CharField(max_length=100, default='USA')


class PaymentConfirmSerializer(serializers.Serializer):
    """Sent by client after Stripe confirms on the frontend."""
    payment_intent_id = serializers.CharField(max_length=250)
