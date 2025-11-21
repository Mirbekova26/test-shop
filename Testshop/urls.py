from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from products.views import ProductViewSet

router = DefaultRouter()
router.register(r'products', ProductViewSet, basename='products')

urlpatterns = [
    path('admin/', admin.site.urls),
    path("api/", include("users.urls")),
    path("api/", include(router.urls)),     # <--- ВАЖНО
    path('docs/', include('Testshop.yasg')),
]
