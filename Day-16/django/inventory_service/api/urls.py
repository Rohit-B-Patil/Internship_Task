from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import InventoryView

router = DefaultRouter()
router.register(r'inventories', InventoryView)

urlpatterns = [
    path('api/', include(router.urls))
]
