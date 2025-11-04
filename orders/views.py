from rest_framework import viewsets
from .models import Order
from .serializers import OrderSerializer
from django.shortcuts import render

# API
class OrderViewSet(viewsets.ModelViewSet):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer

def order_list(request):
    orders = Order.objects.all()
    return render(request, 'orders.html', {'orders': orders})
