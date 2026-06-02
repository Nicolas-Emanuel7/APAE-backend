from rest_framework.routers import DefaultRouter

from .views import (
    AdminConfiguracaoPixViewSet,
    AdminMeiosDoacaoViewSet,
    AdminNecessidadesDoacaoViewSet,
    PublicConfiguracaoPixViewSet,
    PublicMeiosDoacaoViewSet,
    PublicNecessidadesDoacaoViewSet,
)

router_public = DefaultRouter()
router_public.register(
    "pix",
    PublicConfiguracaoPixViewSet,
    basename="doacoes-pix-public",
)
router_public.register(
    "meios",
    PublicMeiosDoacaoViewSet,
    basename="doacoes-meios-public",
)
router_public.register(
    "necessidades",
    PublicNecessidadesDoacaoViewSet,
    basename="doacoes-necessidades-public",
)

router_admin = DefaultRouter()
router_admin.register(
    "pix",
    AdminConfiguracaoPixViewSet,
    basename="doacoes-pix-admin",
)
router_admin.register(
    "meios",
    AdminMeiosDoacaoViewSet,
    basename="doacoes-meios-admin",
)
router_admin.register(
    "necessidades",
    AdminNecessidadesDoacaoViewSet,
    basename="doacoes-necessidades-admin",
)

public_urlpatterns = router_public.urls
admin_urlpatterns = router_admin.urls
