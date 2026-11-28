"""Forms for the Marketplace application."""

from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import Group, User

from .models import (
    Order,
    OrderItem,
    Product,
    ProductReview,
    Store,
)


class RegisterForm(UserCreationForm):
    """Registration form supporting Buyer and Vendor roles."""

    role = forms.ChoiceField(
        choices=[
            ("buyer", "Buyer"),
            ("vendor", "Vendor"),
        ],
        required=True,
        widget=forms.Select(
            attrs={"class": "form-select"}
        ),
    )
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(
            attrs={"class": "form-control"}
        ),
    )

    class Meta:
        """Metadata configuration for RegisterForm."""

        model = User
        fields = ("username", "email", "role")

    def clean_email(self):
        """Ensure the email address is unique across users."""
        email = (
            self.cleaned_data.get("email", "")
            .strip()
            .lower()
        )
        qs = User.objects.filter(email__iexact=email)
        if self.instance and self.instance.pk:
            qs = qs.exclude(pk=self.instance.pk)
        if qs.exists():
            raise forms.ValidationError(
                "An account with this email already "
                "exists."
            )
        return email

    def save(self, commit=True):
        """Save user and assign to Buyers or Vendors group."""
        user = super().save(commit=False)
        user.email = self.cleaned_data["email"]
        if commit:
            user.save()
            role = self.cleaned_data.get("role")
            group_name = (
                "Vendors"
                if role == "vendor"
                else "Buyers"
            )
            group, _ = Group.objects.get_or_create(
                name=group_name
            )
            user.groups.add(group)
        return user


class StoreForm(forms.ModelForm):
    """Form for creating and updating vendor stores."""

    class Meta:
        """Metadata configuration for StoreForm."""

        model = Store
        fields = ("name", "description")
        widgets = {
            "name": forms.TextInput(
                attrs={"class": "form-control"}
            ),
            "description": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 4,
                }
            ),
        }


class ProductForm(forms.ModelForm):
    """Form for creating and updating store products."""

    class Meta:
        """Metadata configuration for ProductForm."""

        model = Product
        fields = (
            "store",
            "name",
            "description",
            "base_price",
            "stock",
            "image",
            "is_active",
        )
        widgets = {
            "store": forms.Select(
                attrs={"class": "form-select"}
            ),
            "name": forms.TextInput(
                attrs={"class": "form-control"}
            ),
            "description": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 4,
                }
            ),
            "base_price": forms.NumberInput(
                attrs={"class": "form-control"}
            ),
            "stock": forms.NumberInput(
                attrs={"class": "form-control"}
            ),
            "image": forms.ClearableFileInput(
                attrs={"class": "form-control"}
            ),
            "is_active": forms.CheckboxInput(
                attrs={"class": "form-check-input"}
            ),
        }


class ProductReviewForm(forms.ModelForm):
    """Form for submitting ratings and reviews over time."""

    stage = forms.ChoiceField(
        choices=ProductReview.STAGE_CHOICES,
        required=False,
        initial="INITIAL_USE",
        widget=forms.Select(
            attrs={"class": "form-select"}
        ),
    )

    class Meta:
        """Metadata for ProductReviewForm."""

        model = ProductReview
        fields = ("stage", "rating", "comment")
        widgets = {
            "rating": forms.Select(
                attrs={"class": "form-select"}
            ),
            "comment": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 3,
                }
            ),
        }

    def clean_stage(self):
        """Default to INITIAL_USE when stage is omitted."""
        stage = self.cleaned_data.get("stage")
        return stage or "INITIAL_USE"


class TrackingForm(forms.ModelForm):
    """Form for item fulfillment and tracking details."""

    class Meta:
        """Metadata configuration for TrackingForm."""

        model = OrderItem
        fields = (
            "item_status",
            "carrier_name",
            "tracking_number",
        )
        widgets = {
            "item_status": forms.Select(
                attrs={"class": "form-select"}
            ),
            "carrier_name": forms.TextInput(
                attrs={"class": "form-control"}
            ),
            "tracking_number": forms.TextInput(
                attrs={"class": "form-control"}
            ),
        }


class OrderStatusForm(forms.ModelForm):
    """Form for updating the parent Order status."""

    class Meta:
        """Metadata for OrderStatusForm."""

        model = Order
        fields = ("status",)
        widgets = {
            "status": forms.Select(
                attrs={"class": "form-select"}
            ),
        }
