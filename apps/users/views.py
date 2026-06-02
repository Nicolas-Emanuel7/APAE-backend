from drf_spectacular.utils import extend_schema
from rest_framework import status
from rest_framework.decorators import action
from rest_framework.mixins import (
    CreateModelMixin,
    DestroyModelMixin,
    ListModelMixin,
    RetrieveModelMixin,
    UpdateModelMixin,
)
from rest_framework.permissions import (
    AllowAny,
    IsAuthenticated,
)
from rest_framework.response import Response
from rest_framework.viewsets import GenericViewSet
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
)

from apps.core.throttles import LoginRateThrottle

from .models import User
from .permissions import IsAdminUserCustom
from .serializers import (
    AdminCreateUserSerializer,
    AdminUpdateUserSerializer,
    UpdateMyDataSerializer,
    UpdatePasswordSerializer,
    UserMeSerializer,
)


@extend_schema(tags=["Autenticação"])
class LoginView(TokenObtainPairView):
    """Login JWT com rate limit restritivo (anti brute force)."""

    throttle_classes = [LoginRateThrottle]


@extend_schema(tags=["Usuários Admin"])
class AdminUsersViewSet(
    CreateModelMixin,
    RetrieveModelMixin,
    ListModelMixin,
    UpdateModelMixin,
    DestroyModelMixin,
    GenericViewSet,
):

    permission_classes = [IsAdminUserCustom]

    def get_queryset(self):

        return User.objects.filter(is_active=True, is_staff=True)

    def get_serializer_class(self):

        if self.action == "create":
            return AdminCreateUserSerializer

        if self.action in ["update", "partial_update"]:
            return AdminUpdateUserSerializer

        return UserMeSerializer

    def create(self, request, *args, **kwargs):

        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        output = UserMeSerializer(user, context=self.get_serializer_context())
        return Response(output.data, status=status.HTTP_201_CREATED)

    def destroy(self, request, *args, **kwargs):

        user = self.get_object()

        if not user.is_active:
            return Response(
                {"detail": "Usuário já está desativado."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        user.is_active = False
        user.save()

        return Response(status=status.HTTP_204_NO_CONTENT)


@extend_schema(tags=["Autenticação"])
class AuthViewSet(GenericViewSet):

    queryset = User.objects.all()

    @action(
        detail=False,
        methods=["post"],
        permission_classes=[AllowAny],
        url_path="solicitar-recuperacao-senha",
    )
    def solicitar_recuperacao_senha(self, request):

        return Response({"detail": "Endpoint ainda não implementado."})

    @action(
        detail=False,
        methods=["post"],
        permission_classes=[AllowAny],
        url_path="recuperar-senha",
    )
    def recuperar_senha(self, request):

        return Response({"detail": "Endpoint ainda não implementado."})

    @action(
        detail=False,
        methods=["post"],
        permission_classes=[IsAuthenticated],
        url_path="solicitar-confirmar-email",
    )
    def solicitar_confirmar_email(self, request):

        user = request.user

        if user.email_confirmado:
            return Response(
                {"detail": "Email já confirmado."}, status=status.HTTP_400_BAD_REQUEST
            )

        return Response({"detail": "Endpoint ainda não implementado."})

    @action(
        detail=False,
        methods=["post"],
        permission_classes=[AllowAny],
        url_path="confirmar-email",
    )
    def confirmar_email(self, request):

        return Response({"detail": "Endpoint ainda não implementado."})

    @action(
        detail=False,
        methods=["get"],
        permission_classes=[IsAuthenticated],
        url_path="buscar-dados",
    )
    def buscar_dados(self, request):

        serializer = UserMeSerializer(request.user)

        return Response(serializer.data)

    @action(
        detail=False,
        methods=["patch"],
        permission_classes=[IsAuthenticated],
        url_path="atualizar-dados",
    )
    def atualizar_dados(self, request):

        serializer = UpdateMyDataSerializer(
            request.user, data=request.data, partial=True
        )

        serializer.is_valid(raise_exception=True)

        serializer.save()

        return Response(serializer.data)

    @action(
        detail=False,
        methods=["patch"],
        permission_classes=[IsAuthenticated],
        url_path="atualizar-senha",
    )
    def atualizar_senha(self, request):

        serializer = UpdatePasswordSerializer(
            data=request.data, context={"request": request}
        )

        serializer.is_valid(raise_exception=True)

        serializer.save()

        return Response({"detail": "Senha atualizada com sucesso."})
