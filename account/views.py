from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework import status
from rest_framework.response import Response
from django.contrib.auth import authenticate
from account.serializers import UserLoginSerializer, UserRegistationSerializer
from rest_framework_simplejwt.tokens import RefreshToken


#===========Create Token Manually docs in Django REST Framework SimpleJWT =============#
def get_tokens_for_user(user):
    refresh = RefreshToken.for_user(user)

    return {
        'refresh': str(refresh),
        'access': str(refresh.access_token),
    }


class UserRegistationView(APIView):
    def post(self, request):
        serialier = UserRegistationSerializer(data = request.data)

        if serialier.is_valid(raise_exception=True):
            user = serialier.save()
            token = get_tokens_for_user(user)
            return Response({ "token": token, "detail": "User registered successfully"},
                         status=status.HTTP_201_CREATED)
        return Response(serialier.errors, status=status.HTTP_400_BAD_REQUEST)
    


class UserLoginView(APIView):
    def post(self, request):
        serializer = UserLoginSerializer(data=request.data)
        print("Request Data:", request.data)
        if serializer.is_valid(raise_exception=True):
            email = serializer.validated_data.get('email')
            password = serializer.validated_data.get('password')

            print(f"Email: {email}, Password: {password}")
            user = authenticate(email=email, password=password)

            if user is not None:
                token = get_tokens_for_user(user)
                return Response({"token": token, "detail": "User login Successfully"},
                         status=status.HTTP_200_OK)
            else:
                return Response({"error": "Invalid email or password"},
                         status=status.HTTP_401_UNAUTHORIZED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)