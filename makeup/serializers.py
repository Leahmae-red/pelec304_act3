from rest_framework import serializers
from .models import MakeupProduct


class MakeupProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = MakeupProduct
        fields = [
            "id",
            "name",
            "brand",
            "category",
            "shade",
            "finish",
            "description",
            "price",
            "stock",
            "is_available",
            "created_at",
        ]