from django.contrib import admin
from .models import MakeupProduct

@admin.register(MakeupProduct)
class MakeupProductAdmin(admin.ModelAdmin):
    list_display = ("id", "brand", "name", "category", "shade", "price", "stock")
    list_filter = ("category", "finish", "brand")
    search_fields = ("name", "brand", "shade")