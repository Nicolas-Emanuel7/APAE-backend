from django_filters.rest_framework import DjangoFilterBackend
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

from .filters import GaleriaItemFilter
from .models import GaleriaImagem, GaleriaItem
from .pagination import GaleriaPagination
from .permissions import IsAdminUserCustom
from .serializers import (
    AdminCreateGaleriaItemSerializer,
    AdminUpdateGaleriaImagemSerializer,
    AdminUpdateGaleriaItemSerializer,
    GaleriaItemAdminSerializer,
    GaleriaItemPublicSerializer,
    ReordenarGaleriaImagemSerializer,
    UploadCapaSerializer,
    UploadGaleriaImagemSerializer,
)
from .services import GaleriaImagemService, GaleriaItemService


@extend_schema(tags=["Galeria Admin"])
class AdminGaleriaItemViewSet(
    CreateModelMixin,
    RetrieveModelMixin,
    ListModelMixin,
    UpdateModelMixin,
    DestroyModelMixin,
    GenericViewSet,
):
    permission_classes = [IsAdminUserCustom]

    def get_queryset(self):
        return GaleriaItem.objects.filter(ativo=True)

    def get_serializer_class(self):
        if self.action == "create":
            return AdminCreateGaleriaItemSerializer
        if self.action in ["update", "partial_update"]:
            return AdminUpdateGaleriaItemSerializer
        if self.action == "upload_capa":
            return UploadCapaSerializer
        if self.action == "upload_imagens":
            return UploadGaleriaImagemSerializer
        if self.action == "reordenar_imagens":
            return ReordenarGaleriaImagemSerializer
        return GaleriaItemAdminSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        item = serializer.save()
        output = GaleriaItemAdminSerializer(item, context=self.get_serializer_context())
        return Response(output.data, status=status.HTTP_201_CREATED)

    def destroy(self, request, *args, **kwargs):
        item = self.get_object()
        GaleriaItemService.soft_delete(item)
        return Response(status=status.HTTP_204_NO_CONTENT)

    @action(detail=True, methods=["patch"], url_path="upload-capa")
    def upload_capa(self, request, pk=None):
        item = self.get_object()
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        item = GaleriaItemService.definir_capa(item, serializer.validated_data["capa"])
        return Response(
            GaleriaItemAdminSerializer(item, context=self.get_serializer_context()).data
        )

    @action(detail=True, methods=["post"], url_path="upload-imagens")
    def upload_imagens(self, request, pk=None):
        item = self.get_object()
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        GaleriaImagemService.adicionar_imagens(
            item, serializer.validated_data["imagens"]
        )
        return Response(
            GaleriaItemAdminSerializer(
                item, context=self.get_serializer_context()
            ).data,
            status=status.HTTP_201_CREATED,
        )

    @action(detail=True, methods=["patch"], url_path="reordenar-imagens")
    def reordenar_imagens(self, request, pk=None):
        item = self.get_object()
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        GaleriaImagemService.reordenar(item, serializer.validated_data["ordens"])
        return Response(
            GaleriaItemAdminSerializer(item, context=self.get_serializer_context()).data
        )


@extend_schema(tags=["Galeria Admin"])
class AdminGaleriaImagemViewSet(
    RetrieveModelMixin,
    UpdateModelMixin,
    DestroyModelMixin,
    GenericViewSet,
):
    permission_classes = [IsAdminUserCustom]
    serializer_class = AdminUpdateGaleriaImagemSerializer

    def get_queryset(self):
        return GaleriaImagem.objects.filter(ativo=True)

    def destroy(self, request, *args, **kwargs):
        imagem = self.get_object()
        GaleriaImagemService.soft_delete(imagem)
        return Response(status=status.HTTP_204_NO_CONTENT)


@extend_schema(tags=["Galeria Institucional"])
class PublicGaleriaItemViewSet(
    ListModelMixin,
    RetrieveModelMixin,
    GenericViewSet,
):
    permission_classes = []
    authentication_classes = []
    serializer_class = GaleriaItemPublicSerializer
    pagination_class = GaleriaPagination
    filter_backends = [DjangoFilterBackend]
    filterset_class = GaleriaItemFilter

    def get_queryset(self):
        return GaleriaItem.objects.filter(
            ativo=True, visivel_publicamente=True
        ).order_by("-data_evento")
