from rest_framework.routers import DefaultRouter

from .views import (
    AdminCategoriasViewSet,
    AdminDocumentosViewSet,
    PublicCategoriasViewSet,
    PublicDocumentosViewSet,
)

router_public = DefaultRouter()
router_public.register(
    "categorias", PublicCategoriasViewSet, basename="transparencia-categorias-public"
)
router_public.register(
    "documentos", PublicDocumentosViewSet, basename="transparencia-documentos-public"
)

router_admin = DefaultRouter()
router_admin.register(
    "categorias", AdminCategoriasViewSet, basename="transparencia-categorias-admin"
)
router_admin.register(
    "documentos", AdminDocumentosViewSet, basename="transparencia-documentos-admin"
)

public_urlpatterns = router_public.urls
admin_urlpatterns = router_admin.urls
