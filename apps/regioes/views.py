from drf_spectacular.utils import extend_schema
from rest_framework import status
from rest_framework.mixins import (
    CreateModelMixin,
    DestroyModelMixin,
    ListModelMixin,
    RetrieveModelMixin,
    UpdateModelMixin,
)
from rest_framework.response import Response
from rest_framework.viewsets import GenericViewSet

from .models import Regiao
from .permissions import IsAdminUserCustom
from .serializers import (
    AdminCreateRegiaoSerializer,
    AdminRetrieveRegiaoSerializer,
    AdminUpdateRegiaoSerializer,
    RegiaoPublicSerializer,
)
from .services import RegiaoService


@extend_schema(tags=["Regiões Admin"])
class AdminRegioesViewSet(
    CreateModelMixin,
    RetrieveModelMixin,
    ListModelMixin,
    UpdateModelMixin,
    DestroyModelMixin,
    GenericViewSet,
):
    permission_classes = [IsAdminUserCustom]

    def get_queryset(self):
        return Regiao.objects.filter(ativo=True)

    def get_serializer_class(self):
        if self.action == "create":
            return AdminCreateRegiaoSerializer
        if self.action in ["update", "partial_update"]:
            return AdminUpdateRegiaoSerializer
        return AdminRetrieveRegiaoSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        regiao = serializer.save()
        output = AdminRetrieveRegiaoSerializer(
            regiao, context=self.get_serializer_context()
        )
        return Response(output.data, status=status.HTTP_201_CREATED)

    def destroy(self, request, *args, **kwargs):
        regiao = self.get_object()
        RegiaoService.soft_delete(regiao)
        return Response(status=status.HTTP_204_NO_CONTENT)


@extend_schema(tags=["Regiões Atendidas"])
class PublicRegioesViewSet(
    ListModelMixin,
    RetrieveModelMixin,
    GenericViewSet,
):
    permission_classes = []
    authentication_classes = []
    serializer_class = RegiaoPublicSerializer

    def get_queryset(self):
        return Regiao.objects.filter(ativo=True).order_by("ordem_exibicao")
