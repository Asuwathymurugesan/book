from django.urls import path
from .views import get_users, create_user, get_Userbyid

urlpatterns = [
    path('users/',get_users,name='get_users'),
    path('users/create',create_user,name='create_user'),
    path('product/get_product/<int:pk>',get_Userbyid,name='get_userbyid'),
]

