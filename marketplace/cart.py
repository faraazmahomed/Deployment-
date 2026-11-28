"""Session-based shopping cart for the Marketplace app."""

from decimal import Decimal

from .models import Product, Store


def _session_user_is_vendor(request):
    """Return True if the request user is a vendor."""
    user = getattr(request, "user", None)
    if not user or not user.is_authenticated:
        return False
    return (
        user.groups.filter(name="Vendors").exists()
        or user.is_staff
        or Store.objects.filter(owner=user).exists()
    )


class Cart:
    """Manage session-based cart items and totals."""

    def __init__(self, request):
        """Initialize the cart from the active session."""
        self.disabled = _session_user_is_vendor(request)
        self.session = request.session
        if self.disabled:
            self.cart = {}
            return
        cart = self.session.get("cart")
        if not cart:
            cart = self.session["cart"] = {}
        self.cart = cart

    def add(
        self, product, quantity=1, update_quantity=False
    ):
        """Add a product or update its quantity in cart."""
        if self.disabled:
            return
        product_id = str(product.pk)
        if product_id not in self.cart:
            self.cart[product_id] = {
                "quantity": 0,
                "price": str(product.base_price),
            }
        if update_quantity:
            self.cart[product_id]["quantity"] = quantity
        else:
            self.cart[product_id]["quantity"] += (
                quantity
            )
        self.save()

    def save(self):
        """Mark the session as modified to save cart."""
        self.session.modified = True

    def remove(self, product):
        """Remove a product entry from the cart."""
        if self.disabled:
            return
        product_id = str(product.pk)
        if product_id in self.cart:
            del self.cart[product_id]
            self.save()

    def __iter__(self):
        """Iterate over cart items with Product objects."""
        if self.disabled:
            return
        product_ids = self.cart.keys()
        products = Product.objects.filter(
            pk__in=product_ids
        )
        cart_copy = self.cart.copy()
        for product in products:
            cart_copy[str(product.pk)]["product"] = (
                product
            )
        for item in cart_copy.values():
            item["price"] = Decimal(item["price"])
            item["total_price"] = (
                item["price"] * item["quantity"]
            )
            yield item

    def __len__(self):
        """Return total item units in the cart."""
        if self.disabled:
            return 0
        return sum(
            item["quantity"] for item in self.cart.values()
        )

    def get_total_price(self):
        """Return cumulative monetary total of the cart."""
        if self.disabled:
            return Decimal("0.00")
        return sum(
            Decimal(item["price"]) * item["quantity"]
            for item in self.cart.values()
        )

    def clear(self):
        """Remove the cart dictionary from the session."""
        if "cart" in self.session:
            del self.session["cart"]
            self.save()
