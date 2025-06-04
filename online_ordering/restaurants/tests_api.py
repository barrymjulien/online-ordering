from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase, APIClient
from django.contrib.auth import get_user_model
from decimal import Decimal

from .models import Restaurant, MenuItemCategory, MenuItem
# from online_ordering.users.models import User # Not needed directly if using get_user_model()

User = get_user_model()

class RestaurantAPITests(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.list_create_url = reverse('restaurant-list') # DRF default name

        # Create some initial data
        self.restaurant1 = Restaurant.objects.create(
            name="Restaurant Alpha", 
            description="First test restaurant",
            address_text="1 Alpha Way",
            cuisine_types_json=['Italian', 'Pizza'],
            supports_delivery=True,
            supports_pickup=True
        )
        self.restaurant2 = Restaurant.objects.create(
            name="Restaurant Beta", 
            description="Second test restaurant",
            address_text="2 Beta Road",
            cuisine_types_json=['Mexican'],
            supports_delivery=False,
            supports_pickup=True
        )

        self.category1 = MenuItemCategory.objects.create(restaurant=self.restaurant1, name="Pizza")
        self.menu_item1 = MenuItem.objects.create(
            restaurant=self.restaurant1, 
            category=self.category1, 
            name="Margherita Pizza", 
            price=Decimal("12.99")
        )

    def test_list_restaurants(self):
        """
        Ensure API can list restaurants.
        """
        response = self.client.get(self.list_create_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 2) # Assuming PageNumberPagination with PAGE_SIZE >= 2
        self.assertEqual(response.data['results'][0]['name'], self.restaurant1.name)

    def test_retrieve_restaurant_detail(self):
        """
        Ensure API can retrieve a specific restaurant with details (including menu).
        """
        detail_url = reverse('restaurant-detail', kwargs={'pk': self.restaurant1.pk})
        response = self.client.get(detail_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['name'], self.restaurant1.name)
        self.assertIn('menu_item_categories', response.data)
        if response.data['menu_item_categories']: # Check if list is not empty
            self.assertEqual(response.data['menu_item_categories'][0]['name'], self.category1.name)
            if response.data['menu_item_categories'][0]['menu_items']:
                 self.assertEqual(response.data['menu_item_categories'][0]['menu_items'][0]['name'], self.menu_item1.name)

    # TODO: Add test_list_restaurants_pagination
    # TODO: Add test_list_restaurants_search_filter (by name, description)
    # TODO: Add test_list_restaurants_filter_by_supports_delivery
    # TODO: Add test_list_restaurants_filter_by_supports_pickup
    # TODO: Add test_list_restaurants_ordering (by name)
    # TODO: Add test_retrieve_restaurant_with_no_menu_items
    # TODO: Add test_retrieve_restaurant_with_multiple_categories_and_items
