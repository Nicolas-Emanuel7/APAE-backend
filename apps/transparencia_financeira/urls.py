from rest_framework.routers import DefaultRouter

from .views import (
    AdminCategoriasFinanceirasViewSet,
    AdminMovimentacoesFinanceirasViewSet,
    PublicCategoriasFinanceirasViewSet,
    PublicMovimentacoesFinanceirasViewSet,
)

router_public = DefaultRouter()
router_public.register(
    "categorias",
    PublicCategoriasFinanceirasViewSet,
    basename="transparencia-financeira-categorias-public",
)
router_public.register(
    "movimentacoes",
    PublicMovimentacoesFinanceirasViewSet,
    basename="transparencia-financeira-movimentacoes-public",
)

router_admin = DefaultRouter()
router_admin.register(
    "categorias",
    AdminCategoriasFinanceirasViewSet,
    basename="transparencia-financeira-categorias-admin",
)
router_admin.register(
    "movimentacoes",
    AdminMovimentacoesFinanceirasViewSet,
    basename="transparencia-financeira-movimentacoes-admin",
)

public_urlpatterns = router_public.urls
admin_urlpatterns = router_admin.urls
