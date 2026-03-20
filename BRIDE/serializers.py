from django.contrib.auth.models import User
from rest_framework import serializers
from .models import Ride

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email','password']
        extra_kwargs = {'password': {'write_only': True},
                        'id': {'read_only': True}}
    def create(self, validated_data):
        user = User.objects.create_user(**validated_data)
        return user
    
class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

class RideSerializer(serializers.ModelSerializer):
    rider_name = serializers.CharField(source='rider.username', read_only=True)
    driver_name = serializers.CharField(source='driver.username', read_only=True)
    class Meta:
        model = Ride
        fields = '__all__'

    def validate_rider(self, value):
        if not User.objects.filter(id=value.id).exists():
            raise serializers.ValidationError("Rider does not exist.")
        return value