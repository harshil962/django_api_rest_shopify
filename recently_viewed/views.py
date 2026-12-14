from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from .models import RecentlyViewedProduct
from .serializers import RecentlyViewedProductSerializer


# POST API - Save recently viewed product
@api_view(['POST'])
def save_recently_viewed(request):

    serializer = RecentlyViewedProductSerializer(
        data=request.data
    )

    if serializer.is_valid():

        visitor_id = serializer.validated_data['visitor_id']
        product_id = serializer.validated_data['product_id']
        defaults = dict(serializer.validated_data)

        # Keep an existing category when older storefront code omits it.
        # New Django tracker requests can provide category explicitly.
        if 'category' not in request.data:
            defaults.pop('category', None)

        product, created = RecentlyViewedProduct.objects.update_or_create(
            visitor_id=visitor_id,
            product_id=product_id,
            defaults=defaults
        )

        return Response({
            'success': True,
            'message': 'Product saved successfully',
            'product': RecentlyViewedProductSerializer(product).data
        }, status=status.HTTP_201_CREATED)

    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )


# GET API - Get visitor browsing history
@api_view(['GET'])
def get_recently_viewed(request, visitor_id):

    products = RecentlyViewedProduct.objects.filter(
        visitor_id=visitor_id
    ).order_by('-viewed_at')

    serializer = RecentlyViewedProductSerializer(
        products,
        many=True
    )

    return Response({
        'success': True,
        'total_products': products.count(),
        'products': serializer.data
    })


@api_view(['DELETE'])
def delete_recently_viewed(request, visitor_id):

    deleted_count, _ = RecentlyViewedProduct.objects.filter(
        visitor_id=visitor_id
    ).delete()

    return Response({
        'success': True,
        'message': 'Browsing history cleared',
        'deleted_products': deleted_count
    })
