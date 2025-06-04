from rest_framework import serializers
from .models import User

class UserRegistrationSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, required=True, style={'input_type': 'password'})
    password2 = serializers.CharField(write_only=True, required=True, label='Confirm password', style={'input_type': 'password'})

    class Meta:
        model = User
        fields = ('username', 'email', 'password', 'password2', 'phone_number', 'first_name', 'last_name') # Add other fields as needed
        extra_kwargs = {
            'first_name': {'required': False},
            'last_name': {'required': False},
            'phone_number': {'required': False}
        }

    def validate(self, attrs):
        if attrs['password'] != attrs['password2']:
            raise serializers.ValidationError({"password": "Password fields didn't match."})
        # Add more validations if needed (e.g. email uniqueness handled by model)
        return attrs

    def create(self, validated_data):
        validated_data.pop('password2')
        user = User.objects.create_user(**validated_data)
        # user.set_password(validated_data['password']) # create_user handles this
        # user.save()
        return user

class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id', 'username', 'email', 'first_name', 'last_name', 'phone_number')
        read_only_fields = ('username', 'email') # Or make username updatable if needed, email usually fixed or separate verification

from .models import Address # Add this import

class AddressSerializer(serializers.ModelSerializer):
    class Meta:
        model = Address
        fields = ('id', 'user', 'street', 'city', 'state', 'postal_code', 'country', 'address_type', 'is_default')
        read_only_fields = ('user',) # User will be set from request.user

    def validate_is_default(self, value):
        user = self.context['request'].user
        if value:
            Address.objects.filter(user=user, is_default=True).update(is_default=False)
        return value

    def create(self, validated_data):
        validated_data['user'] = self.context['request'].user
        # If this is the only address, make it default
        if not Address.objects.filter(user=validated_data['user']).exists():
            validated_data['is_default'] = True
        elif validated_data.get('is_default'):
            # Ensure only one default address logic handled in validate_is_default or here
            pass
        return super().create(validated_data)
