from django.contrib.auth.models import User
from django.db import models
from product_app.models import ProductDetails

# Create your models here.

class Cart(models.Model):
    # user = models.OneToOneField(User, on_delete=models.CASCADE)
    Created_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)

    @property
    def total_price(self):
        return sum(item.total_price for item in self.items.all())

    @property
    def total_items(self):
        return sum(item.quantity for item in self.items.all())

    # def __str__(self):
    #     return f"Cart({self.user.username})"

    # class Meta:
    #     constraints = [
    #         models.UniqueConstraint(fields=['user', 'is_active'], name='unique_active_cart')
    #     ]


class CartItem(models.Model):
    cart = models.ForeignKey(Cart, related_name="items", on_delete=models.CASCADE)
    product = models.ForeignKey(ProductDetails, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)

    @property
    def total_price(self):
        return self.product.product.final_price * self.quantity

    def __str__(self):
        return f"{self.product.product.title} x {self.quantity}"
