from django.contrib import admin
from .models import Product, Order, ContactMessage, UserProfile

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'price', 'stock', 'featured', 'created_at']
    list_filter = ['category', 'featured', 'created_at']
    search_fields = ['name', 'category', 'description']
    list_editable = ['stock', 'featured', 'price']
    readonly_fields = ['created_at', 'updated_at']
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'category', 'description')
        }),
        ('Pricing', {
            'fields': ('price', 'original_price')
        }),
        ('Inventory', {
            'fields': ('stock', 'sizes', 'colors')
        }),
        ('Display', {
            'fields': ('image', 'featured', 'rating', 'reviews')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at')
        }),
    )

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ['order_id', 'customer_name', 'email', 'phone', 'total', 'status', 'payment_method', 'created_at']
    list_filter = ['status', 'payment_method', 'created_at']
    search_fields = ['order_id', 'customer_name', 'email', 'phone']
    list_editable = ['status']
    readonly_fields = ['order_id', 'created_at', 'updated_at']
    fieldsets = (
        ('Order Information', {
            'fields': ('order_id', 'status', 'created_at', 'updated_at')
        }),
        ('Customer Details', {
            'fields': ('customer_name', 'email', 'phone', 'address')
        }),
        ('Order Details', {
            'fields': ('items', 'total', 'payment_method')
        }),
    )

@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'subject', 'is_read', 'created_at']
    list_filter = ['is_read', 'created_at']
    search_fields = ['name', 'email', 'subject', 'message']
    list_editable = ['is_read']
    readonly_fields = ['created_at']
    fieldsets = (
        ('Message Information', {
            'fields': ('name', 'email', 'subject', 'message', 'is_read', 'created_at')
        }),
    )

@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'phone', 'created_at']
    search_fields = ['user__username', 'user__email', 'phone']
    readonly_fields = ['created_at']
