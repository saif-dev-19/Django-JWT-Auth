from rest_framework import serializers
from account.models import CustomUser as User


class UserRegistationSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['username', 'email', 'password','tc']
        extra_kwargs = {'password': {'write_only': True}}


    def validate(self, data):
        password = data.get('password')
        if len(password) < 6:
            raise serializers.ValidationError("Password must be at least 6 characters long.")
        if password is None:
            raise serializers.ValidationError("Password is required.")
        return data
    
    def create(self, validated_data):
        user = User.objects.create_user(
            email=validated_data['email'],
            password=validated_data['password'],
            tc=validated_data['tc']
        )
        return user

    
class UserLoginSerializer(serializers.ModelSerializer):
    email = serializers.EmailField(max_length=255)
    class Meta:
        model = User
        fields = ['email', 'password']
        extra_kwargs = {'password': {'write_only': True}}
    

