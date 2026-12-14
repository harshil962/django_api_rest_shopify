from rest_framework import serializers
from .models import RecentlyViewedProduct


class RecentlyViewedProductSerializer(serializers.ModelSerializer):

    class Meta:
        model = RecentlyViewedProduct
        fields = '__all__'
        read_only_fields = ['id', 'viewed_at', 'created_at']