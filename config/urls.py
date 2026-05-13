from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path, include

from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

from drf_spectacular.views import (
    SpectacularAPIView,
    SpectacularSwaggerView,
    SpectacularRedocView,
)

from apps.servicos.urls import public_urlpatterns as servicos_public_urls
from apps.servicos.urls import admin_urlpatterns as servicos_admin_urls
from apps.regioes.urls import public_urlpatterns as regioes_public_urls
from apps.regioes.urls import admin_urlpatterns as regioes_admin_urls

urlpatterns = [
    path('admin/', admin.site.urls),

    # JWT
    path('api/token/', TokenObtainPairView.as_view()),
    path('api/token/refresh/', TokenRefreshView.as_view()),

    # Swagger/OpenAPI
    path(
        'api/schema/',
        SpectacularAPIView.as_view(),
        name='schema'
    ),

    path(
        'api/docs/',
        SpectacularSwaggerView.as_view(url_name='schema'),
        name='swagger-ui'
    ),

    path(
        'api/redoc/',
        SpectacularRedocView.as_view(url_name='schema'),
        name='redoc'
    ),

    # Apps
    path('api/v1/noticias/', include('apps.noticias.urls')),
    path('api/v1/servicos/', include(servicos_public_urls)),
    path('api/v1/admin/servicos/', include(servicos_admin_urls)),
    path('api/v1/regioes/', include(regioes_public_urls)),
    path('api/v1/admin/regioes/', include(regioes_admin_urls)),
]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)