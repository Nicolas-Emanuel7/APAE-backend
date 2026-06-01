from rest_framework.routers import DefaultRouter

from .views import AdminCampanhasViewSet, PublicCampanhasViewSet

router_public = DefaultRouter()
router_public.register("", PublicCampanhasViewSet, basename="campanhas-public")

router_admin = DefaultRouter()
router_admin.register("", AdminCampanhasViewSet, basename="campanhas-admin")

public_urlpatterns = router_public.urls
admin_urlpatterns = router_admin.urls
