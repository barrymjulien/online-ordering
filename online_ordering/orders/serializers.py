from rest_framework import serializers
from .models import Order, OrderItem
# Ensure correct import paths based on your project structure
from online_ordering.restaurants.models import MenuItem 
from online_ordering.users.serializers import AddressSerializer # For displaying delivery address
from online_ordering.restaurants.serializers import MenuItemSerializer as RestaurantMenuItemSerializer # For displaying menu item details in order

class OrderItemCreateSerializer(serializers.Serializer): # Not a ModelSerializer
    menu_item_id = serializers.IntegerField()
    quantity = serializers.IntegerField(min_value=1)

class OrderItemDetailSerializer(serializers.ModelSerializer):
    menu_item = RestaurantMenuItemSerializer(read_only=True) # Display full menu item details

    class Meta:
        model = OrderItem
        fields = ('id', 'menu_item', 'quantity', 'price_at_order_time', 'subtotal')

class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemDetailSerializer(many=True, read_only=True)
    delivery_address_details = AddressSerializer(source='delivery_address', read_only=True) # Display full address
    user = serializers.StringRelatedField() # Or a nested User serializer
    restaurant = serializers.StringRelatedField() # Or a nested Restaurant serializer

    class Meta:
        model = Order
        fields = ('id', 'user', 'restaurant', 'status', 'order_type', 'delivery_address', 'delivery_address_details',
                  'estimated_delivery_pickup_time', 'total_amount', 'items', 'created_at', 'updated_at')
        read_only_fields = ('user', 'status', 'total_amount', 'created_at', 'updated_at', 'items', 'delivery_address_details')

class OrderCreateSerializer(serializers.ModelSerializer):
    items = OrderItemCreateSerializer(many=True, write_only=True)
    restaurant_id = serializers.IntegerField(write_only=True)
    delivery_address_id = serializers.IntegerField(required=False, allow_null=True, write_only=True)

    class Meta:
        model = Order
        fields = ('restaurant_id', 'order_type', 'delivery_address_id', 'items')

    def validate(self, data):
        if data.get('order_type') == 'delivery' and not data.get('delivery_address_id'):
            raise serializers.ValidationError("Delivery address is required for delivery orders.")
        # Further validation: check if restaurant_id is valid, menu_item_ids are valid and belong to the restaurant, address_id belongs to user.
        # These checks can also be done in the view or service layer.
        return data
