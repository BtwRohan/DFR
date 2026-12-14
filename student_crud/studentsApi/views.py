from rest_framework import viewsets
from .models import studentEntity
from .serializers import studentEntitySerializer

class studentViewSet(viewsets.ModelViewSet):
    queryset = studentEntity.objects.all()
    serializer_class = studentEntitySerializer

# Create your views here.
