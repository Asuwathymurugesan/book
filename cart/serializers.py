from rest_framework import serializers
from .models import cart

class cartserializer(serializers.ModelSerializer):
    class Meta:
        model=cart
        fields='__all__'