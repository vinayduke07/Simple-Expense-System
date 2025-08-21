from rest_framework import serializers
from django.contrib.auth import authenticate
from .models import User

# creating the Register serializer and validator here,,,,,
class RegisterSerializer(serializers.ModelSerializer):

    password = serializers.CharField(write_only=True, min_length=6)

    class Meta:
        model = User
        # defneing the fields here.............
        fields = ["email", "name", "password"]

    # defneing the email validator...........
    def validate_email(self, value):
        if User.objects.filter(email=value).exists():
            raise serializers.ValidationError("Email already exists")
        return value


# definfing the Login serializer...............
class LoginSerializer(serializers.Serializer):
    # defining the email and password...........
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)

    #Login validator for the user........
    def validate(self, data):
        email = data.get("email")
        password = data.get("password")
        user = authenticate(email=email, password=password)
        if not user:
            raise serializers.ValidationError("Invalid credentials...")
        data["user"] = user
        return data
