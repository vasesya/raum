from django.conf import settings
from .models import Cart, CartItem
from apps.catalog.models import Product

class CartService:
    def __init__(self, request):
        self.request = request
        self.session = request.session
        self.cart = self._get_cart()

    def _get_cart(self):
        """
        Get the cart for the current user or session.
        If authenticated, check for user's cart.
        If anonymous, rely on session key.
        """
        if self.request.user.is_authenticated:
            cart, created = Cart.objects.get_or_create(user=self.request.user)
            return cart
        
        # Anonymous user
        session_key = self.session.session_key
        if not session_key:
            self.session.save()
            session_key = self.session.session_key
            
        cart, created = Cart.objects.get_or_create(session_key=session_key, user=None)
        return cart

    def add(self, product, quantity=1):
        """
        Add a product to the cart or update its quantity.
        """
        cart_item, created = CartItem.objects.get_or_create(
            cart=self.cart,
            product=product,
            defaults={'quantity': 0}
        )
        # If item already exists, we might want to just set quantity or add to it
        # For now, let's assume adding to existing quantity unless specified
        if not created:
             cart_item.quantity += quantity
        else:
             cart_item.quantity = quantity
             
        cart_item.save()
        return cart_item

    def remove(self, product):
        """
        Remove a product from the cart.
        """
        CartItem.objects.filter(cart=self.cart, product=product).delete()

    def update_quantity(self, product, quantity):
        """
        Update the quantity of a product in the cart.
        """
        if quantity > 0:
            cart_item, created = CartItem.objects.get_or_create(
                cart=self.cart,
                product=product
            )
            cart_item.quantity = quantity
            cart_item.save()
        else:
            self.remove(product)

    def clear(self):
        """
        Clear all items from the cart.
        """
        self.cart.items.all().delete()
    
    def get_cart(self):
        return self.cart

    def __iter__(self):
        """
        Iterate over the items in the cart and get the products from the database.
        """
        return iter(self.cart.items.all())

    def __len__(self):
        """
        Count all items in the cart.
        """
        return self.cart.total_items
