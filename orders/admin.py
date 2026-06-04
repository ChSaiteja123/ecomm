from django.contrib import admin
from django.utils.html import format_html
from .models import Order, OrderItem


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    raw_id_fields = ['product']
    extra = 0
    readonly_fields = ['get_cost']
    fields = ['product', 'price', 'quantity', 'get_cost']

    def get_cost(self, obj):
        return f'${obj.get_cost()}'
    get_cost.short_description = 'Subtotal'


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = [
        'order_number', 'user', 'full_name', 'email',
        'formatted_total', 'colored_status', 'payment_badge',
        'created_at'
    ]
    list_filter = ['status', 'payment_status', 'created_at', 'country']
    search_fields = ['order_number', 'email', 'first_name', 'last_name', 'user__username']
    inlines = [OrderItemInline]
    readonly_fields = ['order_number', 'created_at', 'updated_at', 'order_summary']
    date_hierarchy = 'created_at'
    ordering = ['-created_at']

    fieldsets = (
        ('Order Information', {
            'fields': ('order_number', 'user', 'order_summary')
        }),
        ('Customer Details', {
            'fields': ('first_name', 'last_name', 'email', 'phone')
        }),
        ('Shipping Address', {
            'fields': ('address', 'city', 'state', 'zip_code', 'country')
        }),
        ('Order Status', {
            'fields': ('total_amount', 'status', 'payment_status', 'payment_method')
        }),
        ('Payment Details', {
            'fields': ('stripe_payment_intent',),
            'classes': ('collapse',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

    # Custom admin actions
    actions = [
        'mark_as_processing',
        'mark_as_shipped',
        'mark_as_delivered',
        'mark_as_cancelled',
        'mark_payment_completed',
    ]

    def full_name(self, obj):
        return f'{obj.first_name} {obj.last_name}'
    full_name.short_description = 'Customer'

    def formatted_total(self, obj):
        return format_html(
            '<strong style="color:#198754;">${}</strong>',
            obj.total_amount
        )
    formatted_total.short_description = 'Total'
    formatted_total.admin_order_field = 'total_amount'

    def colored_status(self, obj):
        colors = {
            'pending':    ('warning',  '🕐'),
            'processing': ('primary',  '⚙️'),
            'shipped':    ('info',     '🚚'),
            'delivered':  ('success',  '✅'),
            'cancelled':  ('danger',   '❌'),
        }
        bg, icon = colors.get(obj.status, ('secondary', '•'))
        return format_html(
            '<span class="badge" style="background:var(--bs-{}); padding:5px 10px;">'
            '{} {}</span>',
            bg, icon, obj.get_status_display()
        )
    colored_status.short_description = 'Order Status'
    colored_status.admin_order_field = 'status'

    def payment_badge(self, obj):
        colors = {
            'pending':   ('#ffc107', '⏳'),
            'completed': ('#198754', '✅'),
            'failed':    ('#dc3545', '❌'),
        }
        color, icon = colors.get(obj.payment_status, ('#6c757d', '?'))
        return format_html(
            '<span style="color: {}; font-weight: bold;">{} {}</span>',
            color, icon, obj.get_payment_status_display()
        )
    payment_badge.short_description = 'Payment'
    payment_badge.admin_order_field = 'payment_status'

    def order_summary(self, obj):
        items = obj.items.all()
        if not items:
            return 'No items'
        rows = ''.join(
            f'<tr><td>{i.product.name}</td>'
            f'<td style="text-align:center;">{i.quantity}</td>'
            f'<td style="text-align:right;">${i.get_cost()}</td></tr>'
            for i in items
        )
        return format_html(
            '<table style="width:100%; border-collapse:collapse;">'
            '<thead><tr style="background:#f8f9fa;">'
            '<th style="text-align:left; padding:4px;">Product</th>'
            '<th style="text-align:center; padding:4px;">Qty</th>'
            '<th style="text-align:right; padding:4px;">Subtotal</th>'
            '</tr></thead><tbody>{}</tbody>'
            '<tfoot><tr><th colspan="2" style="text-align:right; padding:4px;">Total:</th>'
            '<th style="text-align:right; padding:4px;">${}</th></tr></tfoot>'
            '</table>',
            mark_safe(rows),
            obj.total_amount
        )
    order_summary.short_description = 'Order Summary'

    @admin.action(description='⚙️ Mark selected orders as Processing')
    def mark_as_processing(self, request, queryset):
        count = queryset.update(status='processing')
        self.message_user(request, f'{count} order(s) marked as Processing.')

    @admin.action(description='🚚 Mark selected orders as Shipped')
    def mark_as_shipped(self, request, queryset):
        count = queryset.update(status='shipped')
        self.message_user(request, f'{count} order(s) marked as Shipped.')

    @admin.action(description='✅ Mark selected orders as Delivered')
    def mark_as_delivered(self, request, queryset):
        count = queryset.update(status='delivered')
        self.message_user(request, f'{count} order(s) marked as Delivered.')

    @admin.action(description='❌ Mark selected orders as Cancelled')
    def mark_as_cancelled(self, request, queryset):
        count = queryset.update(status='cancelled')
        self.message_user(request, f'{count} order(s) marked as Cancelled.')

    @admin.action(description='💳 Mark payment as Completed')
    def mark_payment_completed(self, request, queryset):
        count = queryset.update(payment_status='completed')
        self.message_user(request, f'{count} order(s) payment marked as Completed.')


# Mark imported symbol used in order_summary
from django.utils.safestring import mark_safe  # noqa: E402,F401
