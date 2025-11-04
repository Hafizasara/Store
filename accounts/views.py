from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from .models import Profile, CartItem, Checkout, Order
from products.models import Flowers
from django.contrib.auth.decorators import login_required


def signup_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        User.objects.create_user(username=username, password=password)
        messages.success(request, "Account created!")
        return redirect('login')
    return render(request, 'accounts/signup.html')

def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('home')
        messages.error(request, "Invalid credentials")
    return render(request, 'accounts/login.html')

def logout_view(request):
    logout(request)
    return redirect('login')


def profile_view(request):
    profile = Profile.objects.get(user=request.user)
    return render(request, 'accounts/profile.html', {'profile': profile})

@login_required
def cart_view(request):
    items = CartItem.objects.filter(user=request.user)
    total = sum(item.flower.price * item.quantity for item in items)
    return render(request, 'accounts/cart.html', {'items': items, 'total': total})


@login_required
def add_to_cart(request, product_id):
    product = get_object_or_404(Flowers, id=product_id)
    cart_item, created = CartItem.objects.get_or_create(user=request.user, flower=product)

    if not created:
        cart_item.quantity += 1
        cart_item.save()
        messages.info(request, f"Added another {product.name} to your cart.")
    else:
        messages.success(request, f"{product.name} added to your cart!")

    return redirect('cart')

@login_required
def remove_from_cart(request, item_id):
    item = get_object_or_404(CartItem, id=item_id, user=request.user)
    item.delete()
    messages.success(request, f"{item.flower.name} removed from cart.")
    return redirect('cart')


@login_required
def checkout_view(request):
    if request.method == 'POST':
        address = request.POST.get('address')
        if not address:
            messages.error(request, "Please enter your address.")
            return redirect('checkout')

        items = CartItem.objects.filter(user=request.user)
        if not items.exists():
            messages.error(request, "Your cart is empty.")
            return redirect('cart')

        for item in items:
            Checkout.objects.create(
                user=request.user,
                product=item.flower,
                quantity=item.quantity,
                address=address
            )
            Order.objects.create(
                user=request.user,
                product=item.flower,
                quantity=item.quantity,
                address=address
            )

        items.delete()  # empty cart
        messages.success(request, "Order placed successfully!")
        return redirect('profile')

    return render(request, 'accounts/checkout.html')
