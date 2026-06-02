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
from rest_framework.response import Response
from rest_framework.viewsets import GenericViewSet

from .models import ConfiguracaoPix, MeioDoacao, NecessidadeDoacao
from .permissions import IsAdminUserCustom
from .serializers import (
    AdminCreateConfiguracaoPixSerializer,
    AdminCreateMeioDoacaoSerializer,
    AdminCreateNecessidadeDoacaoSerializer,
    AdminUpdateConfiguracaoPixSerializer,
    AdminUpdateMeioDoacaoSerializer,
    AdminUpdateNecessidadeDoacaoSerializer,
    ConfiguracaoPixAdminSerializer,
    ConfiguracaoPixPublicSerializer,
    MeioDoacaoAdminSerializer,
    MeioDoacaoPublicSerializer,
    NecessidadeDoacaoAdminSerializer,
    NecessidadeDoacaoPublicSerializer,
    UploadQrCodeSerializer,
)
from .services import (
    ConfiguracaoPixService,
    MeioDoacaoService,
    NecessidadeDoacaoService,
)


@extend_schema(tags=["Doações Admin"])
class AdminConfiguracaoPixViewSet(
    CreateModelMixin,
    RetrieveModelMixin,
    ListModelMixin,
    UpdateModelMixin,
    DestroyModelMixin,
    GenericViewSet,
):
    permission_classes = [IsAdminUserCustom]

    def get_queryset(self):
        return ConfiguracaoPix.objects.filter(ativo=True)

    def get_serializer_class(self):
        if self.action == "create":
            return AdminCreateConfiguracaoPixSerializer
        if self.action in ["update", "partial_update"]:
            return AdminUpdateConfiguracaoPixSerializer
        if self.action == "upload_qr_code":
            return UploadQrCodeSerializer
        return ConfiguracaoPixAdminSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        configuracao = serializer.save()
        output = ConfiguracaoPixAdminSerializer(
            configuracao, context=self.get_serializer_context()
        )
        return Response(output.data, status=status.HTTP_201_CREATED)

    def destroy(self, request, *args, **kwargs):
        configuracao = self.get_object()
        ConfiguracaoPixService.soft_delete(configuracao)
        return Response(status=status.HTTP_204_NO_CONTENT)

    @action(detail=True, methods=["patch"], url_path="upload-qr-code")
    def upload_qr_code(self, request, pk=None):
        configuracao = self.get_object()
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        configuracao = ConfiguracaoPixService.definir_qr_code(
            configuracao, serializer.validated_data["qr_code_imagem"]
        )
        return Response(
            ConfiguracaoPixAdminSerializer(
                configuracao, context=self.get_serializer_context()
            ).data
        )


@extend_schema(tags=["Doações Admin"])
class AdminMeiosDoacaoViewSet(
    CreateModelMixin,
    RetrieveModelMixin,
    ListModelMixin,
    UpdateModelMixin,
    DestroyModelMixin,
    GenericViewSet,
):
    permission_classes = [IsAdminUserCustom]

    def get_queryset(self):
        return MeioDoacao.objects.filter(ativo=True)

    def get_serializer_class(self):
        if self.action == "create":
            return AdminCreateMeioDoacaoSerializer
        if self.action in ["update", "partial_update"]:
            return AdminUpdateMeioDoacaoSerializer
        return MeioDoacaoAdminSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        meio = serializer.save()
        output = MeioDoacaoAdminSerializer(meio, context=self.get_serializer_context())
        return Response(output.data, status=status.HTTP_201_CREATED)

    def destroy(self, request, *args, **kwargs):
        meio = self.get_object()
        MeioDoacaoService.soft_delete(meio)
        return Response(status=status.HTTP_204_NO_CONTENT)


@extend_schema(tags=["Doações Admin"])
class AdminNecessidadesDoacaoViewSet(
    CreateModelMixin,
    RetrieveModelMixin,
    ListModelMixin,
    UpdateModelMixin,
    DestroyModelMixin,
    GenericViewSet,
):
    permission_classes = [IsAdminUserCustom]

    def get_queryset(self):
        return NecessidadeDoacao.objects.filter(ativo=True)

    def get_serializer_class(self):
        if self.action == "create":
            return AdminCreateNecessidadeDoacaoSerializer
        if self.action in ["update", "partial_update"]:
            return AdminUpdateNecessidadeDoacaoSerializer
        return NecessidadeDoacaoAdminSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        necessidade = serializer.save()
        output = NecessidadeDoacaoAdminSerializer(
            necessidade, context=self.get_serializer_context()
        )
        return Response(output.data, status=status.HTTP_201_CREATED)

    def destroy(self, request, *args, **kwargs):
        necessidade = self.get_object()
        NecessidadeDoacaoService.soft_delete(necessidade)
        return Response(status=status.HTTP_204_NO_CONTENT)


@extend_schema(tags=["Doações"])
class PublicConfiguracaoPixViewSet(
    ListModelMixin,
    RetrieveModelMixin,
    GenericViewSet,
):
    permission_classes = []
    authentication_classes = []
    serializer_class = ConfiguracaoPixPublicSerializer

    def get_queryset(self):
        return ConfiguracaoPix.objects.filter(ativo=True)


@extend_schema(tags=["Doações"])
class PublicMeiosDoacaoViewSet(
    ListModelMixin,
    RetrieveModelMixin,
    GenericViewSet,
):
    permission_classes = []
    authentication_classes = []
    serializer_class = MeioDoacaoPublicSerializer

    def get_queryset(self):
        return MeioDoacao.objects.filter(ativo=True).order_by("ordem_exibicao")


@extend_schema(tags=["Doações"])
class PublicNecessidadesDoacaoViewSet(
    ListModelMixin,
    RetrieveModelMixin,
    GenericViewSet,
):
    permission_classes = []
    authentication_classes = []
    serializer_class = NecessidadeDoacaoPublicSerializer

    def get_queryset(self):
        return NecessidadeDoacao.objects.filter(ativo=True)
