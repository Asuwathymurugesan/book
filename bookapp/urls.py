from django.urls import path
from .views import get_users, create_User, update_User,delete_User


urlpatterns = [
    
    
    path('users/',get_users,name='get_users'),
    path('users/create',create_User,name='create_User'),
    path('product/update/<int:pk>',update_User,name='update_User'),
    path('product/delete/<int:pk>',delete_User,name='delete_User'),
]