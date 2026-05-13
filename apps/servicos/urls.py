from rest_framework.routers import DefaultRouter

from .views import AdminServicosViewSet, PublicServicosViewSet

router_public = DefaultRouter()
router_public.register('', PublicServicosViewSet, basename='servicos-public')

router_admin = DefaultRouter()
router_admin.register('', AdminServicosViewSet, basename='servicos-admin')

public_urlpatterns = router_public.urls
admin_urlpatterns = router_admin.urls
