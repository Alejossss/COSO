from django.urls import path

from .api.views import CompraAPIView
from .views import CompraView, InventarioView

urlpatterns = [
    path('compra/<int:libro_id>/', CompraView.as_view(), name='finalizar_compra'),
    path('inventario/', InventarioView.as_view(), name='inventario'),
    path('api/v1/comprar/', CompraAPIView.as_view(), name='api_comprar'),
]
