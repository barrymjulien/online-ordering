from rest_framework import serializers
from .models import Restaurant, MenuItemCategory, MenuItem

class MenuItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = MenuItem
        fields = ('id', 'name', 'description', 'price', 'image_url', 'availability_status', 'category') # Keep category ID for now

class MenuItemCategorySerializer(serializers.ModelSerializer):
    menu_items = MenuItemSerializer(many=True, read_only=True) # Nested items

    class Meta:
        model = MenuItemCategory
        fields = ('id', 'name', 'description', 'menu_items')

class RestaurantSerializer(serializers.ModelSerializer):
    # For listing, you might want a simpler representation
    class Meta:
        model = Restaurant
        fields = ('id', 'name', 'description', 'address_text', 'phone_number', 'opening_hours',
                  'logo_image_url', 'banner_image_url', 'cuisine_types_json', 'supports_delivery', 'supports_pickup')

class RestaurantDetailSerializer(RestaurantSerializer): # Extends base RestaurantSerializer
    menu_item_categories = MenuItemCategorySerializer(many=True, read_only=True) # Nested categories with items

    class Meta(RestaurantSerializer.Meta): # Inherit fields from RestaurantSerializer
        fields = RestaurantSerializer.Meta.fields + ('menu_item_categories',)
