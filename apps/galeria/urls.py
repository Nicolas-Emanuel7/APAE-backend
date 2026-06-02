from rest_framework.routers import DefaultRouter

from .views import (
    AdminGaleriaImagemViewSet,
    AdminGaleriaItemViewSet,
    PublicGaleriaItemViewSet,
)

router_public = DefaultRouter()
router_public.register(
    "galeria",
    PublicGaleriaItemViewSet,
    basename="galeria-public",
)

router_admin = DefaultRouter()
router_admin.register(
    "galeria",
    AdminGaleriaItemViewSet,
    basename="galeria-admin",
)
router_admin.register(
    "galeria-imagens",
    AdminGaleriaImagemViewSet,
    basename="galeria-imagens-admin",
)

public_urlpatterns = router_public.urls
admin_urlpatterns = router_admin.urls
