from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    phone_number = models.CharField(max_length=20, blank=True, null=True)
    # Add other custom fields if necessary
    # Ensure USERNAME_FIELD, REQUIRED_FIELDS are correctly set if customizing

class Address(models.Model):
    user = models.ForeignKey('users.User', related_name='addresses', on_delete=models.CASCADE)
    street = models.CharField(max_length=255)
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    postal_code = models.CharField(max_length=20)
    country = models.CharField(max_length=100)
    address_type = models.CharField(max_length=10, choices=[('home', 'Home'), ('work', 'Work'), ('other', 'Other')], default='home')
    is_default = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.street}, {self.city}"
