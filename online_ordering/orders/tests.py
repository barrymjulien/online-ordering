from django.test import TestCase
from django.contrib.auth import get_user_model
from decimal import Decimal

from ..models import Order, OrderItem
from online_ordering.restaurants.models import Restaurant, MenuItemCategory, MenuItem # Adjusted import
from online_ordering.users.models import Address # For potential future use if Order needs Address

User = get_user_model()

class OrderItemModelTest(TestCase):
    def setUp(self):
        # Create a user
        self.user = User.objects.create_user(username='testuser', password='password123')

        # Create a restaurant
        self.restaurant = Restaurant.objects.create(
            name="Test Restaurant",
            address_text="123 Test St",
            cuisine_types_json=['Test Cuisine']
        )

        # Create a menu item category
        self.category = MenuItemCategory.objects.create(
            restaurant=self.restaurant,
            name="Test Category"
        )

        # Create a menu item
        self.menu_item = MenuItem.objects.create(
            restaurant=self.restaurant,
            category=self.category,
            name="Test Menu Item",
            price=Decimal("10.00")
        )

        # Create an order
        self.order = Order.objects.create(
            user=self.user,
            restaurant=self.restaurant,
            order_type='pickup', # or 'delivery' if address is provided
            # delivery_address=None, # Set if order_type is 'delivery'
            total_amount=Decimal("0.00") # Will be updated by OrderItem saves or other logic
        )

    def test_order_item_subtotal_calculation(self):
        # Create an order item
        order_item = OrderItem.objects.create(
            order=self.order,
            menu_item=self.menu_item,
            quantity=2,
            price_at_order_time=self.menu_item.price # Using current price for test
        )
        # The subtotal should be calculated by the save() method of OrderItem
        self.assertEqual(order_item.subtotal, Decimal("20.00"))

        # Test with a different quantity
        order_item_2 = OrderItem.objects.create(
            order=self.order,
            menu_item=self.menu_item,
            quantity=3,
            price_at_order_time=Decimal("10.50") # Test with a slightly different price
        )
        self.assertEqual(order_item_2.subtotal, Decimal("31.50"))
