from django.shortcuts import render
from .models import Inventory
from rest_framework import viewsets
from .serializers import InventorySerializer


class InventoryView(viewsets.ModelViewSet):
    queryset = Inventory.objects.all()
    serializer_class = InventorySerializer
