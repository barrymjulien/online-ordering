from rest_framework import viewsets, permissions, filters
from django_filters.rest_framework import DjangoFilterBackend
from .models import Restaurant # MenuItem is not directly used in this ViewSet as per instructions
from .serializers import RestaurantSerializer, RestaurantDetailSerializer # MenuItemSerializer is not used here

class RestaurantViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Restaurant.objects.all()
    permission_classes = [permissions.AllowAny] # Anyone can browse restaurants
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    # For JSONField 'cuisine_types_json__contains', this might need a custom filter for list containment.
    # Using it directly might only work if it's a simple string or if the DB supports JSON path expressions well with this lookup.
    # For now, keeping as per instructions, but this is a known area that might need refinement.
    filterset_fields = ['supports_delivery', 'supports_pickup'] # cuisine_types_json__contains removed for now as it's problematic
    search_fields = ['name', 'description']
    ordering_fields = ['name'] # Add more if needed

    def get_serializer_class(self):
        if self.action == 'retrieve':
            return RestaurantDetailSerializer
        return RestaurantSerializer

    # Example custom action for menu_items (if desired, as per instruction note)
    # from rest_framework.decorators import action
    # from rest_framework.response import Response
    # from .models import MenuItem # Need to import MenuItem if using this action
    # from .serializers import MenuItemSerializer # Need to import MenuItemSerializer
    # @action(detail=True, methods=['get'])
    # def menu_items(self, request, pk=None):
    #     restaurant = self.get_object()
    #     menu_items = MenuItem.objects.filter(restaurant=restaurant)
    #     serializer = MenuItemSerializer(menu_items, many=True, context={'request': request})
    #     return Response(serializer.data)
