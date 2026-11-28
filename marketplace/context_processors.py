"""Context processors for the Shopity Marketplace app."""

from .cart import Cart
from .models import Store


def cart_context(request):
    """Add cart only for non-vendor sessions."""
    is_vendor = False
    if request.user.is_authenticated:
        is_vendor = (
            request.user.groups.filter(
                name="Vendors"
            ).exists()
            or request.user.is_staff
            or Store.objects.filter(
                owner=request.user
            ).exists()
        )
    if is_vendor:
        return {"cart": None, "is_buyer": False}
    return {"cart": Cart(request), "is_buyer": True}


def store_context(request):
    """Add vendor store info, role label, and flags."""
    stores = Store.objects.none()
    user_store = None
    is_vendor = False
    is_buyer = False
    role_label = "Guest"

    if request.user.is_authenticated:
        stores = Store.objects.filter(
            owner=request.user
        ).order_by("id")
        user_store = stores.first()
        is_vendor = (
            request.user.groups.filter(
                name="Vendors"
            ).exists()
            or request.user.is_staff
            or stores.exists()
        )
        is_buyer = not is_vendor
        if request.user.is_superuser:
            role_label = "Admin"
        elif is_vendor:
            role_label = "Vendor"
        else:
            role_label = "Buyer"

    return {
        "user_stores": stores,
        "user_store": user_store,
        "is_vendor": is_vendor,
        "is_buyer": is_buyer,
        "role_label": role_label,
    }
