from django.contrib import admin
from .models import Restaurant, MenuItemCategory, MenuItem

@admin.register(Restaurant)
class RestaurantAdmin(admin.ModelAdmin):
    list_display = ('name', 'address_text', 'phone_number', 'supports_delivery', 'supports_pickup')
    search_fields = ('name', 'description', 'address_text')
    list_filter = ('supports_delivery', 'supports_pickup', 'cuisine_types_json') # cuisine_types_json might not be ideal for filtering if it's a complex list
    # For JSONField 'cuisine_types_json', direct filtering might be limited.
    # A custom filter or a different model structure (e.g., ManyToManyField to a CuisineType model) would be better for robust filtering.

@admin.register(MenuItemCategory)
class MenuItemCategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'restaurant', 'description')
    list_filter = ('restaurant',)
    search_fields = ('name', 'restaurant__name')

class MenuItemInline(admin.TabularInline): # Or StackedInline
    model = MenuItem
    extra = 1 # Number of empty forms for new items

@admin.register(MenuItem)
class MenuItemAdmin(admin.ModelAdmin):
    list_display = ('name', 'restaurant', 'category', 'price', 'availability_status')
    list_filter = ('restaurant', 'category', 'availability_status')
    search_fields = ('name', 'description', 'restaurant__name', 'category__name')
    # If MenuItemCategoryAdmin has inlines for MenuItem, then MenuItem might not need separate registration,
    # but direct registration is fine for more detailed control or if not inlined.
    # The instructions imply separate registration for all models.
