from django.db import models

class Restaurant(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    address_text = models.TextField(help_text="Full address as a single text block or link to a structured address if complex") # Or use a structured address model
    phone_number = models.CharField(max_length=20, blank=True)
    opening_hours = models.JSONField(default=dict, help_text="e.g., {'Mon-Fri': '9am-5pm', 'Sat': '10am-2pm'}") # Or a more structured model
    logo_image_url = models.URLField(max_length=500, blank=True, null=True)
    banner_image_url = models.URLField(max_length=500, blank=True, null=True)
    # For cuisine_types, ManyToManyField is generally better for querying than JSONField
    # cuisine_types = models.ManyToManyField('CuisineType', blank=True) # If creating a CuisineType model
    cuisine_types_json = models.JSONField(default=list, help_text="List of cuisine strings, e.g., ['Italian', 'Pizza']") # Alternative
    supports_delivery = models.BooleanField(default=True)
    supports_pickup = models.BooleanField(default=True)

    def __str__(self):
        return self.name

class MenuItemCategory(models.Model):
    restaurant = models.ForeignKey(Restaurant, related_name='menu_item_categories', on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)

    class Meta:
        verbose_name_plural = "Menu Item Categories"

    def __str__(self):
        return f"{self.name} ({self.restaurant.name})"

class MenuItem(models.Model):
    restaurant = models.ForeignKey(Restaurant, related_name='menu_items', on_delete=models.CASCADE)
    category = models.ForeignKey(MenuItemCategory, related_name='menu_items', on_delete=models.CASCADE)
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image_url = models.URLField(max_length=500, blank=True, null=True)
    availability_status = models.BooleanField(default=True, help_text="Is this item currently available?")

    def __str__(self):
        return f"{self.name} - {self.restaurant.name}"
