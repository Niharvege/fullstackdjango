from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.db import models
from .models import Product, Cart, CartItem, Order, OrderItem
from decimal import Decimal


def get_or_create_cart(request):
    """Get or create a cart for the current user or session"""
    if request.user.is_authenticated:
        cart, created = Cart.objects.get_or_create(user=request.user)
    else:
        if not request.session.session_key:
            request.session.create()
        session_key = request.session.session_key
        cart, created = Cart.objects.get_or_create(session_key=session_key)
    return cart


def home(request):
    """Home page view - displays all products"""
    products = Product.objects.filter(is_active=True)
    
    # Search functionality
    search_query = request.GET.get('search', '')
    if search_query:
        products = products.filter(
            models.Q(name__icontains=search_query) | 
            models.Q(description__icontains=search_query)
        )
    
    cart = get_or_create_cart(request)
    
    context = {
        'products': products,
        'cart_items_count': cart.total_items,
        'search_query': search_query,
    }
    return render(request, 'shop/index.html', context)


def product_detail(request, product_id):
    """Product detail page view"""
    product = get_object_or_404(Product, id=product_id, is_active=True)
    cart = get_or_create_cart(request)
    
    context = {
        'product': product,
        'cart_items_count': cart.total_items,
    }
    return render(request, 'shop/product_detail.html', context)


@require_POST
def add_to_cart(request, product_id):
    """Add a product to the cart"""
    product = get_object_or_404(Product, id=product_id, is_active=True)
    cart = get_or_create_cart(request)
    
    quantity = int(request.POST.get('quantity', 1))
    
    # Check if product already in cart
    cart_item, created = CartItem.objects.get_or_create(
        cart=cart,
        product=product,
        defaults={'quantity': quantity}
    )
    
    if not created:
        # Update quantity if item already exists
        cart_item.quantity += quantity
        cart_item.save()
    
    messages.success(request, f'{product.name} added to cart!')
    
    # Return JSON response for AJAX requests
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return JsonResponse({
            'success': True,
            'message': f'{product.name} added to cart!',
            'cart_items_count': cart.total_items
        })
    
    return redirect('cart')


def cart_view(request):
    """Shopping cart page view"""
    cart = get_or_create_cart(request)
    cart_items = cart.items.select_related('product').all()
    
    context = {
        'cart': cart,
        'cart_items': cart_items,
        'cart_items_count': cart.total_items,
    }
    return render(request, 'shop/cart.html', context)


@require_POST
def update_cart_item(request, item_id):
    """Update quantity of a cart item"""
    cart = get_or_create_cart(request)
    cart_item = get_object_or_404(CartItem, id=item_id, cart=cart)
    
    action = request.POST.get('action')
    
    if action == 'increase':
        cart_item.quantity += 1
        cart_item.save()
    elif action == 'decrease':
        if cart_item.quantity > 1:
            cart_item.quantity -= 1
            cart_item.save()
        else:
            cart_item.delete()
            messages.success(request, 'Item removed from cart.')
            return redirect('cart')
    
    messages.success(request, 'Cart updated!')
    return redirect('cart')


@require_POST
def remove_from_cart(request, item_id):
    """Remove an item from the cart"""
    cart = get_or_create_cart(request)
    cart_item = get_object_or_404(CartItem, id=item_id, cart=cart)
    
    product_name = cart_item.product.name
    cart_item.delete()
    
    messages.success(request, f'{product_name} removed from cart.')
    return redirect('cart')


def checkout(request):
    """Checkout page view"""
    cart = get_or_create_cart(request)
    cart_items = cart.items.select_related('product').all()
    
    if not cart_items:
        messages.warning(request, 'Your cart is empty.')
        return redirect('home')
    
    if request.method == 'POST':
        # Process the order
        order = Order.objects.create(
            user=request.user if request.user.is_authenticated else None,
            first_name=request.POST.get('first_name'),
            last_name=request.POST.get('last_name'),
            email=request.POST.get('email'),
            phone=request.POST.get('phone'),
            address=request.POST.get('address'),
            city=request.POST.get('city'),
            state=request.POST.get('state'),
            zip_code=request.POST.get('zip_code'),
            total_amount=cart.total_price
        )
        
        # Create order items from cart items
        for cart_item in cart_items:
            OrderItem.objects.create(
                order=order,
                product=cart_item.product,
                product_name=cart_item.product.name,
                product_price=cart_item.product.price,
                quantity=cart_item.quantity
            )
        
        # Clear the cart
        cart_items.delete()
        
        messages.success(request, f'Order #{order.id} placed successfully! Thank you for your purchase.')
        return redirect('order_confirmation', order_id=order.id)
    
    context = {
        'cart': cart,
        'cart_items': cart_items,
        'cart_items_count': cart.total_items,
    }
    return render(request, 'shop/checkout.html', context)


def order_confirmation(request, order_id):
    """Order confirmation page"""
    order = get_object_or_404(Order, id=order_id)
    order_items = order.items.all()
    cart = get_or_create_cart(request)
    
    context = {
        'order': order,
        'order_items': order_items,
        'cart_items_count': cart.total_items,
    }
    return render(request, 'shop/order_confirmation.html', context)
