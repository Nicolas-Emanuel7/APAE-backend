from rest_framework.routers import DefaultRouter

from .views import AdminRegioesViewSet, PublicRegioesViewSet

router_public = DefaultRouter()
router_public.register("", PublicRegioesViewSet, basename="regioes-public")

router_admin = DefaultRouter()
router_admin.register("", AdminRegioesViewSet, basename="regioes-admin")

public_urlpatterns = router_public.urls
admin_urlpatterns = router_admin.urls
