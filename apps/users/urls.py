from django.urls import path
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import (
    TokenRefreshView,
)

from .views import (
    AdminUsersViewSet,
    AuthViewSet,
    LoginView,
)

router = DefaultRouter()

router.register("admins", AdminUsersViewSet, basename="admins")

router.register("auth", AuthViewSet, basename="auth")

urlpatterns = [
    path("auth/login/", LoginView.as_view(), name="login"),
    path("auth/refresh/", TokenRefreshView.as_view(), name="refresh"),
] + router.urls
