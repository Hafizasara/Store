from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),  # homepage with flowers list (HTML)
    path('flowers/', views.product_list, name='flower-list'),  # API: all flowers
    path('flowers/<int:pk>/', views.product_detail, name='flower-detail'),  # API: single flower
    path('products/', views.product_page, name='product_page'),
]
