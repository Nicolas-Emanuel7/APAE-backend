from rest_framework.routers import DefaultRouter

from .views import AdminInformacoesViewSet, PublicInformacoesViewSet

router_public = DefaultRouter()
router_public.register('', PublicInformacoesViewSet, basename='institucional-public')

router_admin = DefaultRouter()
router_admin.register('', AdminInformacoesViewSet, basename='institucional-admin')

public_urlpatterns = router_public.urls
admin_urlpatterns = router_admin.urls
