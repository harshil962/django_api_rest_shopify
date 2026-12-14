from django.db import models


class RecentlyViewedProduct(models.Model):

    visitor_id = models.CharField(max_length=255)

    product_id = models.CharField(max_length=100)

    title = models.CharField(max_length=255)

    category = models.CharField(
        max_length=255,
        default="Products"
    )

    price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    currency = models.CharField(
        max_length=10,
        default="INR"
    )

    handle = models.CharField(max_length=255)

    image = models.URLField(
        max_length=1000,
        blank=True,
        null=True
    )

    product_url = models.URLField(
        max_length=1000
    )

    description = models.TextField(
        blank=True,
        null=True
    )

    viewed_at = models.DateTimeField(
        auto_now=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:
        ordering = ['-viewed_at']

    def __str__(self):
        return self.title
