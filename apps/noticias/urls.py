from rest_framework.routers import DefaultRouter
from .views import NoticiaViewSet

router = DefaultRouter()
router.register('', NoticiaViewSet)

urlpatterns = router.urls