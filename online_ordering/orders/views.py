from django.db import transaction
from rest_framework import viewsets, permissions, status
from rest_framework.response import Response
from .models import Order, OrderItem
from .serializers import OrderSerializer, OrderCreateSerializer
from online_ordering.restaurants.models import Restaurant, MenuItem # Adjusted import
from online_ordering.users.models import Address # Adjusted import for address validation

class OrderViewSet(viewsets.ModelViewSet):
    queryset = Order.objects.all() # Default queryset
    permission_classes = [permissions.IsAuthenticated]

    def get_serializer_class(self):
        if self.action == 'create':
            return OrderCreateSerializer
        return OrderSerializer # For list, retrieve, update, etc.

    def get_queryset(self):
        # Users can only see their own orders
        return Order.objects.filter(user=self.request.user).prefetch_related('items__menu_item', 'delivery_address')

    def create(self, request, *args, **kwargs): # Changed from perform_create to create for full control over response
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        data = serializer.validated_data
        user = self.request.user
        restaurant_id = data['restaurant_id']
        order_items_data = data['items']
        order_type = data['order_type']
        delivery_address_id = data.get('delivery_address_id')

        try:
            restaurant = Restaurant.objects.get(pk=restaurant_id)
        except Restaurant.DoesNotExist:
            # Using serializers.ValidationError for consistency with serializer validation
            raise serializers.ValidationError({"restaurant_id": "Invalid restaurant."})

        delivery_address = None
        if order_type == 'delivery':
            if not delivery_address_id:
                raise serializers.ValidationError({"delivery_address_id": "Delivery address is required for delivery orders."})
            try:
                delivery_address = Address.objects.get(pk=delivery_address_id, user=user)
            except Address.DoesNotExist:
                raise serializers.ValidationError({"delivery_address_id": "Invalid delivery address or address does not belong to user."})

        total_amount = 0
        order_item_instances_to_create = []

        with transaction.atomic(): # Ensure all or nothing
            order = Order.objects.create(
                user=user,
                restaurant=restaurant,
                order_type=order_type,
                delivery_address=delivery_address,
                status='pending_confirmation' # Initial status
            )

            for item_data in order_items_data:
                try:
                    menu_item = MenuItem.objects.get(pk=item_data['menu_item_id'], restaurant=restaurant, availability_status=True)
                except MenuItem.DoesNotExist:
                    raise serializers.ValidationError(
                        {"items": f"Menu item with ID {item_data['menu_item_id']} not found, not available, or does not belong to this restaurant."}
                    )

                price_at_order_time = menu_item.price # Capture current price
                quantity = item_data['quantity']
                subtotal = price_at_order_time * quantity # This will be recalculated by OrderItem.save() but good to have here for total_amount
                total_amount += subtotal

                order_item_instances_to_create.append(
                    OrderItem(
                        order=order,
                        menu_item=menu_item,
                        quantity=quantity,
                        price_at_order_time=price_at_order_time
                        # subtotal will be calculated on save by the model's save method
                    )
                )
            
            # Bulk create OrderItems
            OrderItem.objects.bulk_create(order_item_instances_to_create)
            
            # Update order total_amount
            order.total_amount = total_amount
            # Add logic for taxes/fees here if applicable (stub for now)
            order.save(update_fields=['total_amount', 'updated_at']) # Specify fields to update

        # Return the full order details using the OrderSerializer
        # Re-fetch to get related items populated correctly by OrderSerializer
        detailed_order = Order.objects.prefetch_related('items__menu_item', 'delivery_address').get(pk=order.pk)
        response_serializer = OrderSerializer(detailed_order, context={'request': self.request})
        headers = self.get_success_headers(response_serializer.data)
        return Response(response_serializer.data, status=status.HTTP_201_CREATED, headers=headers)

    from rest_framework.decorators import action # Add this import for custom actions

    @action(detail=True, methods=['patch'], permission_classes=[permissions.IsAuthenticated])
    def cancel_order(self, request, pk=None):
        order = self.get_object() # Ensures user owns the order via get_queryset
        # Business logic for cancellation window:
        # e.g., if order.status not in ['pending_confirmation', 'confirmed']:
        #    return Response({'detail': 'Order cannot be cancelled at this stage.'}, status=status.HTTP_400_BAD_REQUEST)
        if order.status == 'cancelled':
             return Response({'detail': 'Order is already cancelled.'}, status=status.HTTP_400_BAD_REQUEST)

        # A more robust check for cancellable statuses
        cancellable_statuses = ['pending_confirmation', 'confirmed'] # Define which statuses are cancellable
        if order.status not in cancellable_statuses:
            return Response(
                {'detail': f'Order cannot be cancelled when in "{order.get_status_display()}" status.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        order.status = 'cancelled'
        order.save(update_fields=['status', 'updated_at'])
        # Potentially trigger notifications or refunds here
        serializer = self.get_serializer(order) # Use the default OrderSerializer for the response
        return Response(serializer.data)

    # perform_create is not used if create is overridden like above
    # def perform_create(self, serializer):
    #     # This method would typically be used if we let DRF handle the create response
    #     # by just calling serializer.save() in the create method.
    #     # For complex creation logic like this, overriding create() is often clearer.
    #     pass
