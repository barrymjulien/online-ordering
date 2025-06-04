from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User, Address

class AddressInline(admin.StackedInline): # or TabularInline
    model = Address
    extra = 1 # Number of empty forms to display for new addresses

class UserAdmin(BaseUserAdmin):
    inlines = [AddressInline]
    # If you added custom fields to the User model directly (not AbstractUser fields),
    # you might need to add them to list_display, fieldsets, etc.
    # For example, if 'phone_number' was a new field:
    list_display = BaseUserAdmin.list_display + ('phone_number',)
    
    # Using the simpler method from instructions to add phone_number fieldset
    # This directly appends a new section for 'phone_number'.
    fieldsets = BaseUserAdmin.fieldsets + (
        ('Custom User Info', {'fields': ('phone_number',)}),
    )
    add_fieldsets = BaseUserAdmin.add_fieldsets + (
        (None, {'fields': ('phone_number',)}),
    )
# admin.site.register(Address) # Address is managed via User inline, so not registered separately by default


admin.site.register(User, UserAdmin)
# admin.site.register(Address) # Address is managed via User inline, so not registered separately by default
