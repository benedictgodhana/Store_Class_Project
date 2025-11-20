# products/models.py
from django.db import models
from category.models import Category


class Product(models.Model):
    name = models.CharField(
        max_length=200,
        help_text="Name of the product"
    )
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name="products"
    )
    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        help_text="Price in your currency"
    )
    description = models.TextField(
        blank=True,
        null=True,
        help_text="Optional detailed description"
    )
    image = models.ImageField(
        upload_to="products/",
        blank=True,
        null=True,
        help_text="Product image (optional)"
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Product"
        verbose_name_plural = "Products"