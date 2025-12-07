from django.contrib import admin
from .models import Item, ComboOffer, Order, OrderItem, Notification, StudentProfile


@admin.register(Item)
class ItemAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'is_veg', 'is_fast_prep', 'stock_quantity', 'in_stock', 'created_at')
    list_filter = ('is_veg', 'is_fast_prep', 'in_stock', 'created_at')
    search_fields = ('name', 'description')
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
        ('Basic Info', {
            'fields': ('name', 'description', 'price')
        }),
        ('Type & Preparation', {
            'fields': ('is_veg', 'is_fast_prep')
        }),
        ('Stock Management', {
            'fields': ('stock_quantity', 'in_stock')
        }),
        ('Media', {
            'fields': ('image_url',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(ComboOffer)
class ComboOfferAdmin(admin.ModelAdmin):
    list_display = ('name', 'combo_price', 'is_active', 'created_at')
    list_filter = ('is_active', 'created_at')
    search_fields = ('name', 'description')
    readonly_fields = ('created_at', 'updated_at')
    filter_horizontal = ('items',)
    fieldsets = (
        ('Basic Info', {
            'fields': ('name', 'description')
        }),
        ('Items & Pricing', {
            'fields': ('items', 'combo_price')
        }),
        ('Status', {
            'fields': ('is_active',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = ('price_at_order',)


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'total_amount', 'status', 'pickup_time', 'created_at')
    list_filter = ('status', 'created_at', 'pickup_time')
    search_fields = ('user__username', 'user__email', 'id')
    readonly_fields = ('created_at', 'updated_at')
    inlines = [OrderItemInline]
    fieldsets = (
        ('Order Info', {
            'fields': ('user', 'id')
        }),
        ('Timing', {
            'fields': ('pickup_time', 'created_at', 'updated_at')
        }),
        ('Amount & Status', {
            'fields': ('total_amount', 'status')
        }),
        ('Notes', {
            'fields': ('notes',)
        }),
    )


@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):
    list_display = ('order', 'item', 'quantity', 'price_at_order')
    list_filter = ('order__created_at', 'item')
    search_fields = ('order__id', 'item__name')
    readonly_fields = ('price_at_order',)


@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = ('user', 'title', 'notification_type', 'is_read', 'created_at')
    list_filter = ('notification_type', 'is_read', 'created_at')
    search_fields = ('user__username', 'title', 'message')
    readonly_fields = ('created_at',)
    fieldsets = (
        ('Recipient', {
            'fields': ('user',)
        }),
        ('Content', {
            'fields': ('title', 'message', 'notification_type')
        }),
        ('Status', {
            'fields': ('is_read', 'created_at')
        }),
    )


@admin.register(StudentProfile)
class StudentProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'phone_number', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('user__username', 'user__email', 'phone_number')
    readonly_fields = ('created_at',)
