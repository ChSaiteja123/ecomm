from django.contrib import admin
from django.utils.html import format_html
from django.utils.safestring import mark_safe
from .models import Category, Product, ProductImage


class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra = 1
    fields = ['image', 'alt_text', 'image_preview']
    readonly_fields = ['image_preview']

    def image_preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" style="height:60px; border-radius:4px;" />',
                obj.image.url
            )
        return '—'
    image_preview.short_description = 'Preview'


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'product_count', 'created_at']
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ['name', 'description']
    readonly_fields = ['created_at']

    def product_count(self, obj):
        count = obj.products.count()
        return format_html(
            '<span style="font-weight:bold; color:#0d6efd;">{}</span>', count
        )
    product_count.short_description = 'Products'


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = [
        'image_thumbnail', 'name', 'category', 'price', 'discount_price',
        'stock', 'available', 'featured', 'created_at'
    ]
    list_filter = ['available', 'featured', 'category', 'created_at']
    list_editable = ['price', 'discount_price', 'stock', 'available', 'featured']
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ['name', 'description', 'category__name']
    inlines = [ProductImageInline]
    date_hierarchy = 'created_at'
    readonly_fields = ['created_at', 'updated_at', 'image_preview']
    ordering = ['-created_at']

    fieldsets = (
        ('Basic Information', {
            'fields': ('category', 'name', 'slug', 'description')
        }),
        ('Pricing', {
            'fields': ('price', 'discount_price'),
            'description': 'Set original price and optional discount price.'
        }),
        ('Inventory', {
            'fields': ('stock', 'available', 'featured')
        }),
        ('Media', {
            'fields': ('image', 'image_preview')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

    # Custom actions
    actions = [
        'make_available', 'make_unavailable',
        'mark_as_featured', 'unmark_as_featured',
        'reset_stock_to_100'
    ]

    def image_thumbnail(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" style="height:50px; width:50px; object-fit:cover; border-radius:4px;" />',
                obj.image.url
            )
        return format_html(
            '<span style="color:#dc3545; font-size:10px;">No Image</span>'
        )
    image_thumbnail.short_description = 'Image'

    def image_preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" style="max-height:300px; max-width:400px; border-radius:8px;" />',
                obj.image.url
            )
        return 'No image uploaded'
    image_preview.short_description = 'Image Preview'

    @admin.action(description='✅ Mark selected products as available')
    def make_available(self, request, queryset):
        count = queryset.update(available=True)
        self.message_user(request, f'{count} product(s) marked as available.')

    @admin.action(description='❌ Mark selected products as unavailable')
    def make_unavailable(self, request, queryset):
        count = queryset.update(available=False)
        self.message_user(request, f'{count} product(s) marked as unavailable.')

    @admin.action(description='⭐ Mark selected products as featured')
    def mark_as_featured(self, request, queryset):
        count = queryset.update(featured=True)
        self.message_user(request, f'{count} product(s) marked as featured.')

    @admin.action(description='☆ Remove selected products from featured')
    def unmark_as_featured(self, request, queryset):
        count = queryset.update(featured=False)
        self.message_user(request, f'{count} product(s) removed from featured.')

    @admin.action(description='📦 Reset stock to 100 for selected products')
    def reset_stock_to_100(self, request, queryset):
        count = queryset.update(stock=100)
        self.message_user(request, f'{count} product(s) stock reset to 100.')


@admin.register(ProductImage)
class ProductImageAdmin(admin.ModelAdmin):
    list_display = ['product', 'image_preview', 'alt_text', 'created_at']
    list_filter = ['product__category', 'created_at']
    search_fields = ['product__name', 'alt_text']

    def image_preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" style="height:50px; width:50px; object-fit:cover; border-radius:4px;" />',
                obj.image.url
            )
        return '—'
    image_preview.short_description = 'Preview'
