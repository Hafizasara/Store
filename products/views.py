from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import render
from .models import Flowers
from .serializers import FlowersSerializer

def home(request):
    flowers = Flowers.objects.all()
    return render(request, 'index.html', {'flowers': flowers})


@api_view(['GET','POST'])
def product_list(request):
    if request.method == 'GET':
        flowers = Flowers.objects.all()
        serializer = FlowersSerializer(flowers, many=True)
        return Response(serializer.data)

    if request.method == 'POST':
        serializer = FlowersSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

def product_page(request):
    flowers = Flowers.objects.all()
    return render(request, 'products.html', {'flowers': flowers})

@api_view(['GET', 'PUT', 'DELETE'])
def product_detail(request, pk):
    try:
        flower = Flowers.objects.get(pk=pk)
    except Flowers.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        serializer = FlowersSerializer(flower)
        return Response(serializer.data)

    elif request.method == 'PUT':
        serializer = FlowersSerializer(flower, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == 'DELETE':
        flower.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)