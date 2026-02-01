from django.shortcuts import render, get_object_or_404, redirect
from django.views.decorators.http import require_POST
from apps.catalog.models import Product
from .services import CartService

def cart_detail(request):
    cart_service = CartService(request)
    # Using the same template structure as before/expected by tech.md
    # We pass the service or the cart object itself to the template
    return render(request, 'includes/cart_items.html', {'cart': cart_service.cart})

@require_POST
def cart_add(request, product_id):
    cart_service = CartService(request)
    product = get_object_or_404(Product, pk=product_id)
    
    # Simple quantity handling for now, can be expanded to handle size/color if models supported it
    # Ideally size/color would be part of Product variant or separate fields in CartItem
    # For now, sticking to basic Product adding as per models
    
    cart_service.add(product=product)
    
    # Return updated cart HTML for HTMX
    response = render(request, 'includes/cart_items.html', {'cart': cart_service.cart})
    response['HX-Trigger'] = 'cartUpdated'
    return response

@require_POST
def cart_update(request, product_id):
    cart_service = CartService(request)
    product = get_object_or_404(Product, pk=product_id)
    action = request.POST.get('action')
    
    current_item = cart_service.cart.items.filter(product=product).first()
    if current_item:
        if action == 'increase':
            cart_service.update_quantity(product, current_item.quantity + 1)
        elif action == 'decrease':
            cart_service.update_quantity(product, current_item.quantity - 1)

    return render(request, 'includes/cart_items.html', {'cart': cart_service.cart})

@require_POST
def cart_remove(request, product_id):
    cart_service = CartService(request)
    product = get_object_or_404(Product, pk=product_id)
    cart_service.remove(product)
    
    return render(request, 'includes/cart_items.html', {'cart': cart_service.cart})

@require_POST
def cart_clear(request):
    cart_service = CartService(request)
    cart_service.clear()
    return render(request, 'includes/cart_items.html', {'cart': cart_service.cart})
