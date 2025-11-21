from django.urls import path
from .views import ProductListView, ProductExportView

urlpatterns = [
    path("", ProductListView.as_view()),
    path("export/", ProductExportView.as_view()),
]
