from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase, APIClient
from django.contrib.auth import get_user_model
from decimal import Decimal

from online_ordering.restaurants.models import Restaurant, MenuItemCategory, MenuItem
from online_ordering.users.models import Address
from ..models import Order, OrderItem

User = get_user_model()

class OrderAPITests(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username='testuser', email='test@example.com', password='password123')
        self.client.force_authenticate(user=self.user)

        self.restaurant = Restaurant.objects.create(name="Test Cafe", address_text="456 Test Ave")
        self.category = MenuItemCategory.objects.create(restaurant=self.restaurant, name="Drinks")
        self.menu_item1 = MenuItem.objects.create(
            restaurant=self.restaurant, 
            category=self.category, 
            name="Coffee", 
            price=Decimal("3.50"),
            availability_status=True
        )
        self.menu_item2 = MenuItem.objects.create(
            restaurant=self.restaurant, 
            category=self.category, 
            name="Tea", 
            price=Decimal("2.50"),
            availability_status=True
        )
        self.unavailable_menu_item = MenuItem.objects.create(
            restaurant=self.restaurant,
            category=self.category,
            name="Special Drink (Unavailable)",
            price=Decimal("5.00"),
            availability_status=False
        )

        self.address = Address.objects.create(
            user=self.user, 
            street="123 Delivery Ln", 
            city="Testville", 
            state="TS", 
            postal_code="54321", 
            country="USA"
        )
        
        self.order_list_create_url = reverse('order-list') # DRF default name

    def test_create_pickup_order_success(self):
        """
        Ensure authenticated user can create a pickup order.
        """
        order_data = {
            "restaurant_id": self.restaurant.pk,
            "order_type": "pickup",
            "items": [
                {"menu_item_id": self.menu_item1.pk, "quantity": 2}, # 2 * 3.50 = 7.00
                {"menu_item_id": self.menu_item2.pk, "quantity": 1}  # 1 * 2.50 = 2.50
            ]
        }
        response = self.client.post(self.order_list_create_url, order_data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Order.objects.count(), 1)
        created_order = Order.objects.first()
        self.assertEqual(created_order.user, self.user)
        self.assertEqual(created_order.restaurant, self.restaurant)
        self.assertEqual(created_order.order_type, "pickup")
        self.assertEqual(created_order.items.count(), 2)
        self.assertEqual(created_order.total_amount, Decimal("9.50")) # 7.00 + 2.50

    def test_create_delivery_order_success(self):
        """
        Ensure authenticated user can create a delivery order with a valid address.
        """
        order_data = {
            "restaurant_id": self.restaurant.pk,
            "order_type": "delivery",
            "delivery_address_id": self.address.pk,
            "items": [
                {"menu_item_id": self.menu_item1.pk, "quantity": 1} # 1 * 3.50 = 3.50
            ]
        }
        response = self.client.post(self.order_list_create_url, order_data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        created_order = Order.objects.first()
        self.assertEqual(created_order.delivery_address, self.address)
        self.assertEqual(created_order.total_amount, Decimal("3.50"))

    # TODO: Add test_create_order_fail_delivery_without_address
    # TODO: Add test_create_order_fail_invalid_restaurant_id
    # TODO: Add test_create_order_fail_invalid_menu_item_id
    # TODO: Add test_create_order_fail_menu_item_not_available
    # TODO: Add test_create_order_fail_menu_item_does_not_belong_to_restaurant
    # TODO: Add test_create_order_fail_invalid_address_id (e.g., address belongs to another user)
    # TODO: Add test_list_user_orders (check filtering, pagination)
    # TODO: Add test_retrieve_specific_order_success
    # TODO: Add test_retrieve_order_fail_not_owner
    # TODO: Add test_cancel_order_success (if implemented and within cancellable state)
    # TODO: Add test_cancel_order_fail_already_cancelled
    # TODO: Add test_cancel_order_fail_non_cancellable_status
    # TODO: Add test_create_order_unauthenticated (should fail)
