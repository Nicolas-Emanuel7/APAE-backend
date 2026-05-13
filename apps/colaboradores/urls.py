from rest_framework.routers import DefaultRouter

from .views import AdminColaboradoresViewSet, PublicColaboradoresViewSet

router_public = DefaultRouter()
router_public.register('', PublicColaboradoresViewSet, basename='colaboradores-public')

router_admin = DefaultRouter()
router_admin.register('', AdminColaboradoresViewSet, basename='colaboradores-admin')

public_urlpatterns = router_public.urls
admin_urlpatterns = router_admin.urls
