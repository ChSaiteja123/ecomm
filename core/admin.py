from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.models import User
from django.utils.html import format_html
from django.template.response import TemplateResponse
from django.db.models import Sum
from orders.models import Order

# Customize admin site header
admin.site.site_header  = '🛒 ShopHub Administration'
admin.site.site_title   = 'ShopHub Admin'
admin.site.index_title  = 'Welcome to ShopHub Dashboard'


class ShopHubAdminSite(admin.AdminSite):
    """Custom admin site with dashboard stats"""

    def index(self, request, extra_context=None):
        from store.models import Product
        from django.contrib.auth.models import User as AuthUser

        extra_context = extra_context or {}

        # Aggregate stats
        extra_context['total_products']  = Product.objects.filter(available=True).count()
        extra_context['total_orders']    = Order.objects.count()
        extra_context['total_users']     = AuthUser.objects.filter(is_active=True).count()
        extra_context['pending_orders']  = Order.objects.filter(status='pending').count()
        extra_context['low_stock']       = Product.objects.filter(stock__lt=10, available=True).count()
        revenue = (
            Order.objects
            .filter(payment_status='completed')
            .aggregate(total=Sum('total_amount'))['total'] or 0
        )
        extra_context['total_revenue']   = f'{revenue:,.2f}'
        extra_context['recent_orders']   = Order.objects.select_related('user').order_by('-created_at')[:10]

        return super().index(request, extra_context)


# Replace default admin site with custom one
# This approach patches the existing site so all registrations still work
admin.site.__class__ = ShopHubAdminSite


class OrderInline(admin.TabularInline):
    """Show user's orders inline on User page"""
    model = Order
    fields = ['order_number', 'total_amount', 'status', 'payment_status', 'created_at']
    readonly_fields = ['order_number', 'total_amount', 'status', 'payment_status', 'created_at']
    extra = 0
    can_delete = False
    show_change_link = True
    verbose_name_plural = 'Order History'

    def has_add_permission(self, request, obj=None):
        return False


class CustomUserAdmin(UserAdmin):
    """Enhanced user admin with order info"""
    list_display = [
        'username', 'email', 'first_name', 'last_name',
        'is_staff', 'is_active', 'date_joined', 'order_count'
    ]
    list_filter = ['is_staff', 'is_superuser', 'is_active', 'groups', 'date_joined']
    search_fields = ['username', 'email', 'first_name', 'last_name']
    ordering = ['-date_joined']
    inlines = [OrderInline]

    def order_count(self, obj):
        count = obj.orders.count()
        if count > 0:
            return format_html(
                '<span style="background:#0d6efd; color:white; '
                'padding:2px 8px; border-radius:10px;">{} orders</span>',
                count
            )
        return format_html('<span style="color:#adb5bd;">No orders</span>')
    order_count.short_description = 'Orders'


# Re-register User with enhanced admin
admin.site.unregister(User)
admin.site.register(User, CustomUserAdmin)
