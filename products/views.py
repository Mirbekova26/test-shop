import openpyxl
from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated
from rest_framework.decorators import action
from rest_framework.response import Response
from django.http import HttpResponse
from django.core.cache import cache
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi

from .models import Product
from .serializers import ProductSerializer
from rest_framework import filters
from django_filters.rest_framework import DjangoFilterBackend


class ProductViewSet(ModelViewSet):
    queryset = Product.objects.select_related("category").prefetch_related("tags")
    serializer_class = ProductSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    # Фильтры (автоматически появятся в Swagger)
    filterset_fields = ["category", "price"]
    search_fields = ["name", "description"]
    ordering_fields = ["price", "id"]

    @swagger_auto_schema(
        manual_parameters=[
            openapi.Parameter(
                "cache",
                openapi.IN_QUERY,
                type=openapi.TYPE_BOOLEAN,
                description="Вернуть данные из кэша (true/false)",
            ),
        ]
    )
    def list(self, request, *args, **kwargs):
        use_cache = request.GET.get("cache")

        if use_cache == "true":
            cached_products = cache.get("product_list")
            if cached_products:
                return Response(cached_products)

        queryset = self.filter_queryset(self.get_queryset())
        serializer = self.get_serializer(queryset, many=True)

        cache.set("product_list", serializer.data, timeout=60)
        return Response(serializer.data)

    # Кастомный метод: экспорт в Excel
    @action(detail=False, methods=["get"], url_path="export")
    def export_products(self, request):
        wb = openpyxl.Workbook()
        ws = wb.active
        ws.append(["ID", "Name", "Category", "Price"])

        for p in Product.objects.select_related("category"):
            ws.append([p.id, p.name, p.category.name, p.price])

        response = HttpResponse(
            content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )
        response["Content-Disposition"] = 'attachment; filename="products.xlsx"'
        wb.save(response)
        return response
