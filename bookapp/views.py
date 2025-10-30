
from rest_framework.decorators import api_view

from rest_framework.response import Response
from rest_framework import status
from .models import User
from .serializers import UserSerializer

@api_view(['POST'])
def create_User(request):
    serializer=UserSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data,status=status.HTTP_201_CREATED)
    return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)

@api_view(['PUT'])
def update_User(request,pk):
   product=User.objects.get(pk=pk)
   serializer=UserSerializer(product,data=request.data)
   if serializer.is_valid():
      serializer.save()
      return Response({'message': 'user updated', User: serializer.data},status=status.HTTP_201_CREATED)
   return Response(serializer.error_messages,status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
def get_users(request):
   bookname = request.query_params.get('bookname',None)
   if bookname:
      users = User.objects.filter(bookname__icontains=bookname)
   else:
      users = User.objects.all()
   serializer = UserSerializer(users, many=True)
   return Response(serializer.data)

   
   

   


@api_view(['DELETE'])
def delete_User(request,pk):
   product=User.objects.get(pk=pk)
   product.delete()
   return Response(status=status.HTTP_204_NO_CONTENT)








