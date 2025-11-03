from django.shortcuts import render

# Create your views here.
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import cart
from .serializers import cartserializer

@api_view(['POST']) 
def create_user(request):
    serializer=cartserializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data,status=status.HTTP_201_CREATED)
    return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET']) 
def get_users(request):
     users=cart.objects.all()
     serializer=cartserializer(users,many=True)    
     return Response(serializer.data)

@api_view(['GET'])
def get_Userbyid(request,pk):
   product=cart.objects.get(pk=pk)
   serializer=cartserializer(product)
   return Response(serializer.data)


