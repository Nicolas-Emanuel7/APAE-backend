from rest_framework.routers import DefaultRouter

from .views import AdminServicosViewSet, PublicServicosViewSet

public_router = DefaultRouter()
public_router.register('servicos', PublicServicosViewSet, basename='public-servicos')

admin_router = DefaultRouter()
admin_router.register('admin/servicos', AdminServicosViewSet, basename='admin-servicos')

urlpatterns = public_router.urls + admin_router.urls
