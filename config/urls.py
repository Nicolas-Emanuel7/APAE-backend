from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path
from drf_spectacular.views import (
    SpectacularAPIView,
    SpectacularRedocView,
    SpectacularSwaggerView,
)
from rest_framework_simplejwt.views import (
    TokenRefreshView,
)

from apps.campanhas.urls import admin_urlpatterns as campanhas_admin_urls
from apps.campanhas.urls import public_urlpatterns as campanhas_public_urls
from apps.colaboradores.urls import admin_urlpatterns as colaboradores_admin_urls
from apps.colaboradores.urls import public_urlpatterns as colaboradores_public_urls
from apps.doacoes.urls import admin_urlpatterns as doacoes_admin_urls
from apps.doacoes.urls import public_urlpatterns as doacoes_public_urls
from apps.galeria.urls import admin_urlpatterns as galeria_admin_urls
from apps.galeria.urls import public_urlpatterns as galeria_public_urls
from apps.informacoes_institucionais.urls import (
    admin_urlpatterns as institucional_admin_urls,
)
from apps.informacoes_institucionais.urls import (
    public_urlpatterns as institucional_public_urls,
)
from apps.noticias.urls import admin_urlpatterns as noticias_admin_urls
from apps.noticias.urls import public_urlpatterns as noticias_public_urls
from apps.regioes.urls import admin_urlpatterns as regioes_admin_urls
from apps.regioes.urls import public_urlpatterns as regioes_public_urls
from apps.servicos.urls import admin_urlpatterns as servicos_admin_urls
from apps.servicos.urls import public_urlpatterns as servicos_public_urls
from apps.transparencia_documental.urls import (
    admin_urlpatterns as transparencia_admin_urls,
)
from apps.transparencia_documental.urls import (
    public_urlpatterns as transparencia_public_urls,
)
from apps.transparencia_financeira.urls import (
    admin_urlpatterns as transparencia_financeira_admin_urls,
)
from apps.transparencia_financeira.urls import (
    public_urlpatterns as transparencia_financeira_public_urls,
)
from apps.users.views import LoginView

urlpatterns = [
    path("admin/", admin.site.urls),
    # JWT
    path("api/token/", LoginView.as_view()),
    path("api/token/refresh/", TokenRefreshView.as_view()),
    # Swagger/OpenAPI
    path("api/schema/", SpectacularAPIView.as_view(), name="schema"),
    path(
        "api/docs/",
        SpectacularSwaggerView.as_view(url_name="schema"),
        name="swagger-ui",
    ),
    path("api/redoc/", SpectacularRedocView.as_view(url_name="schema"), name="redoc"),
    # Public endpoints
    path("api/v1/noticias/", include(noticias_public_urls)),
    path("api/v1/servicos/", include(servicos_public_urls)),
    path("api/v1/regioes/", include(regioes_public_urls)),
    path("api/v1/campanhas/", include(campanhas_public_urls)),
    path("api/v1/institucional/", include(institucional_public_urls)),
    path("api/v1/transparencia/", include(transparencia_public_urls)),
    path(
        "api/v1/transparencia-financeira/",
        include(transparencia_financeira_public_urls),
    ),
    # Admin endpoints
    path("api/v1/admin/noticias/", include(noticias_admin_urls)),
    path("api/v1/admin/servicos/", include(servicos_admin_urls)),
    path("api/v1/admin/regioes/", include(regioes_admin_urls)),
    path("api/v1/admin/campanhas/", include(campanhas_admin_urls)),
    path("api/v1/admin/institucional/", include(institucional_admin_urls)),
    path("api/v1/admin/transparencia/", include(transparencia_admin_urls)),
    path(
        "api/v1/admin/transparencia-financeira/",
        include(transparencia_financeira_admin_urls),
    ),
    path("api/v1/colaboradores/", include(colaboradores_public_urls)),
    path("api/v1/admin/colaboradores/", include(colaboradores_admin_urls)),
    path("api/v1/doacoes/", include(doacoes_public_urls)),
    path("api/v1/admin/doacoes/", include(doacoes_admin_urls)),
    path("api/v1/", include(galeria_public_urls)),
    path("api/v1/admin/", include(galeria_admin_urls)),
    # Users / Auth (login, refresh, admins)
    path("api/v1/", include("apps.users.urls")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
