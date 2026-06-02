from django.http import HttpResponseRedirect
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

from .models import TransparenciaCategoria, TransparenciaDocumento
from .permissions import IsAdminUserCustom
from .serializers import (
    AdminCreateCategoriaSerializer,
    AdminCreateDocumentoSerializer,
    AdminRetrieveCategoriaSerializer,
    AdminUpdateCategoriaSerializer,
    AdminUpdateDocumentoSerializer,
    CategoriaPublicSerializer,
    DocumentoAdminSerializer,
    DocumentoPublicSerializer,
)
from .services import (
    TransparenciaCategoriaService,
    TransparenciaDocumentoService,
)


@extend_schema(tags=["Transparência Documental Admin"])
class AdminCategoriasViewSet(
    CreateModelMixin,
    RetrieveModelMixin,
    ListModelMixin,
    UpdateModelMixin,
    DestroyModelMixin,
    GenericViewSet,
):
    permission_classes = [IsAdminUserCustom]

    def get_queryset(self):
        return TransparenciaCategoria.objects.filter(ativo=True)

    def get_serializer_class(self):
        if self.action == "create":
            return AdminCreateCategoriaSerializer
        if self.action in ["update", "partial_update"]:
            return AdminUpdateCategoriaSerializer
        return AdminRetrieveCategoriaSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        categoria = serializer.save()
        output = AdminRetrieveCategoriaSerializer(
            categoria, context=self.get_serializer_context()
        )
        return Response(output.data, status=status.HTTP_201_CREATED)

    def destroy(self, request, *args, **kwargs):
        categoria = self.get_object()
        TransparenciaCategoriaService.soft_delete(categoria)
        return Response(status=status.HTTP_204_NO_CONTENT)


@extend_schema(tags=["Transparência Documental Admin"])
class AdminDocumentosViewSet(
    CreateModelMixin,
    RetrieveModelMixin,
    ListModelMixin,
    UpdateModelMixin,
    DestroyModelMixin,
    GenericViewSet,
):
    permission_classes = [IsAdminUserCustom]

    def get_queryset(self):
        return TransparenciaDocumento.objects.filter(ativo=True)

    def get_serializer_class(self):
        if self.action == "create":
            return AdminCreateDocumentoSerializer
        if self.action in ["update", "partial_update"]:
            return AdminUpdateDocumentoSerializer
        return DocumentoAdminSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        documento = serializer.save()
        output = DocumentoAdminSerializer(
            documento, context=self.get_serializer_context()
        )
        return Response(output.data, status=status.HTTP_201_CREATED)

    def destroy(self, request, *args, **kwargs):
        documento = self.get_object()
        TransparenciaDocumentoService.soft_delete(documento)
        return Response(status=status.HTTP_204_NO_CONTENT)


@extend_schema(tags=["Transparência Documental"])
class PublicCategoriasViewSet(
    ListModelMixin,
    RetrieveModelMixin,
    GenericViewSet,
):
    permission_classes = []
    authentication_classes = []
    serializer_class = CategoriaPublicSerializer

    def get_queryset(self):
        return TransparenciaCategoria.objects.filter(ativo=True).order_by(
            "ordem_exibicao"
        )


@extend_schema(tags=["Transparência Documental"])
class PublicDocumentosViewSet(
    ListModelMixin,
    RetrieveModelMixin,
    GenericViewSet,
):
    permission_classes = []
    authentication_classes = []
    serializer_class = DocumentoPublicSerializer

    def get_queryset(self):
        return TransparenciaDocumento.objects.filter(
            ativo=True, visivel_publicamente=True
        )

    @action(detail=True, methods=["get"], url_path="download")
    def download(self, request, pk=None):
        documento = self.get_object()
        url = TransparenciaDocumentoService.resolver_download(documento)
        return HttpResponseRedirect(url)
