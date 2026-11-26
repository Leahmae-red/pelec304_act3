from django.urls import include, path
from rest_framework.routers import DefaultRouter
from .views import MakeupProductViewSet

router = DefaultRouter()
router.register(r"products", MakeupProductViewSet, basename="makeup-product")

urlpatterns = [
    path("", include(router.urls)),
]