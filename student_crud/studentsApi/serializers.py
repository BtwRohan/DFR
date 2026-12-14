from rest_framework import serializers
from .models import studentEntity

class studentEntitySerializer(serializers.ModelSerializer):
    class Meta:
        model = studentEntity
        fields = '__all__'
