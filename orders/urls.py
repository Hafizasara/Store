from django.urls import path, include
from rest_framework import routers
from .views import OrderViewSet, order_list

router = routers.DefaultRouter()
router.register(r'orders', OrderViewSet)

urlpatterns = [
    path('orders/', order_list, name='order-list'),
    path('api/', include(router.urls)),
]
