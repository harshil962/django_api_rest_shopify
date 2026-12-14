from django.contrib import admin
from .models import RecentlyViewedProduct


@admin.register(RecentlyViewedProduct)
class RecentlyViewedProductAdmin(admin.ModelAdmin):

    list_display = (
        'visitor_id',
        'product_id',
        'title',
        'price',
        'currency',
        'viewed_at',
    )

    search_fields = (
        'visitor_id',
        'product_id',
        'title',
    )

    list_filter = ('currency',)