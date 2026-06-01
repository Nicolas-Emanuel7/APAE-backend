from rest_framework.routers import DefaultRouter

from .views import AdminNoticiasViewSet, PublicNoticiasViewSet

router_public = DefaultRouter()
router_public.register("", PublicNoticiasViewSet, basename="noticias-public")

router_admin = DefaultRouter()
router_admin.register("", AdminNoticiasViewSet, basename="noticias-admin")

public_urlpatterns = router_public.urls
admin_urlpatterns = router_admin.urls
