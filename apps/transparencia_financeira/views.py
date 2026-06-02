from django.http import HttpResponseRedirect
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

from .filters import MovimentacaoFinanceiraFilter
from .models import CategoriaFinanceira, MovimentacaoFinanceira
from .permissions import IsAdminUserCustom
from .serializers import (
    AdminCreateCategoriaFinanceiraSerializer,
    AdminCreateMovimentacaoFinanceiraSerializer,
    AdminRetrieveCategoriaFinanceiraSerializer,
    AdminUpdateCategoriaFinanceiraSerializer,
    AdminUpdateMovimentacaoFinanceiraSerializer,
    CategoriaFinanceiraPublicSerializer,
    MovimentacaoFinanceiraAdminSerializer,
    MovimentacaoFinanceiraPublicSerializer,
    UploadComprovanteSerializer,
)
from .services import CategoriaFinanceiraService, MovimentacaoFinanceiraService


@extend_schema(tags=["Transparência Financeira Admin"])
class AdminCategoriasFinanceirasViewSet(
    CreateModelMixin,
    RetrieveModelMixin,
    ListModelMixin,
    UpdateModelMixin,
    DestroyModelMixin,
    GenericViewSet,
):
    permission_classes = [IsAdminUserCustom]

    def get_queryset(self):
        return CategoriaFinanceira.objects.filter(ativo=True)

    def get_serializer_class(self):
        if self.action == "create":
            return AdminCreateCategoriaFinanceiraSerializer
        if self.action in ["update", "partial_update"]:
            return AdminUpdateCategoriaFinanceiraSerializer
        return AdminRetrieveCategoriaFinanceiraSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        categoria = serializer.save()
        output = AdminRetrieveCategoriaFinanceiraSerializer(
            categoria, context=self.get_serializer_context()
        )
        return Response(output.data, status=status.HTTP_201_CREATED)

    def destroy(self, request, *args, **kwargs):
        categoria = self.get_object()
        CategoriaFinanceiraService.soft_delete(categoria)
        return Response(status=status.HTTP_204_NO_CONTENT)


@extend_schema(tags=["Transparência Financeira Admin"])
class AdminMovimentacoesFinanceirasViewSet(
    CreateModelMixin,
    RetrieveModelMixin,
    ListModelMixin,
    UpdateModelMixin,
    DestroyModelMixin,
    GenericViewSet,
):
    permission_classes = [IsAdminUserCustom]

    def get_queryset(self):
        return MovimentacaoFinanceira.objects.filter(ativo=True)

    def get_serializer_class(self):
        if self.action == "create":
            return AdminCreateMovimentacaoFinanceiraSerializer
        if self.action in ["update", "partial_update"]:
            return AdminUpdateMovimentacaoFinanceiraSerializer
        if self.action == "upload_comprovante":
            return UploadComprovanteSerializer
        return MovimentacaoFinanceiraAdminSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        movimentacao = serializer.save()
        output = MovimentacaoFinanceiraAdminSerializer(
            movimentacao, context=self.get_serializer_context()
        )
        return Response(output.data, status=status.HTTP_201_CREATED)

    def destroy(self, request, *args, **kwargs):
        movimentacao = self.get_object()
        MovimentacaoFinanceiraService.soft_delete(movimentacao)
        return Response(status=status.HTTP_204_NO_CONTENT)

    @action(detail=True, methods=["patch"], url_path="upload-comprovante")
    def upload_comprovante(self, request, pk=None):
        movimentacao = self.get_object()
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        movimentacao = MovimentacaoFinanceiraService.definir_comprovante(
            movimentacao, serializer.validated_data["comprovante"]
        )
        return Response(
            MovimentacaoFinanceiraAdminSerializer(
                movimentacao, context=self.get_serializer_context()
            ).data
        )


@extend_schema(tags=["Transparência Financeira"])
class PublicCategoriasFinanceirasViewSet(
    ListModelMixin,
    RetrieveModelMixin,
    GenericViewSet,
):
    permission_classes = []
    authentication_classes = []
    serializer_class = CategoriaFinanceiraPublicSerializer

    def get_queryset(self):
        return CategoriaFinanceira.objects.filter(ativo=True).order_by("ordem_exibicao")


@extend_schema(tags=["Transparência Financeira"])
class PublicMovimentacoesFinanceirasViewSet(
    ListModelMixin,
    RetrieveModelMixin,
    GenericViewSet,
):
    permission_classes = []
    authentication_classes = []
    serializer_class = MovimentacaoFinanceiraPublicSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_class = MovimentacaoFinanceiraFilter

    def get_queryset(self):
        return MovimentacaoFinanceira.objects.filter(
            ativo=True, visivel_publicamente=True
        )

    @action(detail=True, methods=["get"], url_path="download-comprovante")
    def download_comprovante(self, request, pk=None):
        movimentacao = self.get_object()
        url = MovimentacaoFinanceiraService.resolver_download(movimentacao)
        return HttpResponseRedirect(url)
