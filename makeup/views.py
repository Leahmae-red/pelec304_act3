from rest_framework import filters, viewsets
from .models import MakeupProduct
from .serializers import MakeupProductSerializer


class MakeupProductViewSet(viewsets.ModelViewSet):
    queryset = MakeupProduct.objects.all()
    serializer_class = MakeupProductSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["name", "brand", "category", "shade", "finish"]
    ordering_fields = ["price", "stock", "name", "brand", "id"]