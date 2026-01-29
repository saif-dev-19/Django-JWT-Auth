from django.urls import path, include
from .views import  UserRegistationView, UserLoginView

urlpatterns = [
    path('register/', UserRegistationView.as_view(), name='register'),
    path('login/', UserLoginView.as_view(), name='login'),
]
