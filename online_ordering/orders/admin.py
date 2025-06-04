from django.contrib import admin
from .models import Order, OrderItem

class OrderItemInline(admin.TabularInline): # Or StackedInline
    model = OrderItem
    extra = 0 # Number of empty forms to display
    readonly_fields = ('price_at_order_time', 'subtotal') # These are calculated
    # To make menu_item selectable from the specific restaurant's items,
    # this might need customization if dealing with many menu items across many restaurants.
    # For now, default ForeignKey widget will be used.

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'restaurant', 'status', 'order_type', 'total_amount', 'created_at')
    list_filter = ('status', 'order_type', 'restaurant', 'created_at')
    search_fields = ('user__username', 'restaurant__name', 'id')
    inlines = [OrderItemInline]
    readonly_fields = ('total_amount', 'created_at', 'updated_at', 'user', 'restaurant') # Making user/restaurant RO after creation
    
    # To make delivery_address selectable from the specific user's addresses,
    # this might need customization (e.g., using formfield_for_foreignkey).
    # Default widget will show all addresses.

    # Fieldsets can be used to organize the detail view
    fieldsets = (
        (None, {
            'fields': ('user', 'restaurant', 'status', 'order_type')
        }),
        ('Financials', {
            'fields': ('total_amount',)
        }),
        ('Delivery/Pickup Info', {
            'fields': ('delivery_address', 'estimated_delivery_pickup_time')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at')
        }),
    )

# Basic registration for OrderItem if direct access is needed,
# but often managed via OrderInline. The instructions suggest this.
@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):
    list_display = ('order', 'menu_item_name', 'quantity', 'price_at_order_time', 'subtotal')
    readonly_fields = ('price_at_order_time', 'subtotal')
    list_select_related = ('order', 'menu_item', 'menu_item__restaurant') # Optimize queries

    def menu_item_name(self, obj):
        return obj.menu_item.name
    menu_item_name.short_description = 'Menu Item'
    menu_item_name.admin_order_field = 'menu_item__name' # Allows sorting by menu item name

    # If you want to filter by restaurant in OrderItem admin:
    # list_filter = ('order__restaurant',)
    # search_fields = ('menu_item__name', 'order__id', 'order__user__username')
