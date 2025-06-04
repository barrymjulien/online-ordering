from django.db import models
from django.conf import settings # For settings.AUTH_USER_MODEL

class Order(models.Model):
    STATUS_CHOICES = [
        ('pending_confirmation', 'Pending Confirmation'),
        ('confirmed', 'Confirmed'),
        ('preparing', 'Preparing'),
        ('ready_for_pickup', 'Ready for Pickup'),
        ('out_for_delivery', 'Out for Delivery'),
        ('delivered', 'Delivered'),
        ('picked_up', 'Picked Up'),
        ('cancelled', 'Cancelled'),
    ]
    ORDER_TYPE_CHOICES = [
        ('pickup', 'Pickup'),
        ('delivery', 'Delivery'),
    ]

    user = models.ForeignKey(settings.AUTH_USER_MODEL, related_name='orders', on_delete=models.CASCADE)
    restaurant = models.ForeignKey('restaurants.Restaurant', related_name='orders', on_delete=models.CASCADE)
    status = models.CharField(max_length=30, choices=STATUS_CHOICES, default='pending_confirmation')
    order_type = models.CharField(max_length=10, choices=ORDER_TYPE_CHOICES)
    delivery_address = models.ForeignKey('users.Address', related_name='orders', on_delete=models.SET_NULL, null=True, blank=True)
    estimated_delivery_pickup_time = models.DateTimeField(null=True, blank=True)
    total_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Order {self.id} by {self.user.username} from {self.restaurant.name}"

class OrderItem(models.Model):
    order = models.ForeignKey(Order, related_name='items', on_delete=models.CASCADE)
    menu_item = models.ForeignKey('restaurants.MenuItem', related_name='order_items', on_delete=models.PROTECT) # Protect to avoid deleting menu items that are part of historical orders
    quantity = models.PositiveIntegerField(default=1)
    price_at_order_time = models.DecimalField(max_digits=10, decimal_places=2, help_text="Price of the menu item when the order was placed")
    subtotal = models.DecimalField(max_digits=10, decimal_places=2) # Calculated as quantity * price_at_order_time

    def save(self, *args, **kwargs):
        self.subtotal = self.quantity * self.price_at_order_time
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.quantity} x {self.menu_item.name} for Order {self.order.id}"
