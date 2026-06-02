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

from .models import Servico
from .permissions import IsAdminUserCustom
from .serializers import (
    AdminCreateServicoSerializer,
    AdminRetrieveServicoSerializer,
    AdminUpdateServicoSerializer,
    ServicoPublicSerializer,
)
from .services import ServicoService


@extend_schema(tags=["Serviços Admin"])
class AdminServicosViewSet(
    CreateModelMixin,
    RetrieveModelMixin,
    ListModelMixin,
    UpdateModelMixin,
    DestroyModelMixin,
    GenericViewSet,
):
    permission_classes = [IsAdminUserCustom]

    def get_queryset(self):
        return Servico.objects.filter(ativo=True)

    def get_serializer_class(self):
        if self.action == "create":
            return AdminCreateServicoSerializer
        if self.action in ["update", "partial_update"]:
            return AdminUpdateServicoSerializer
        return AdminRetrieveServicoSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        servico = serializer.save()
        output = AdminRetrieveServicoSerializer(
            servico, context=self.get_serializer_context()
        )
        return Response(output.data, status=status.HTTP_201_CREATED)

    def destroy(self, request, *args, **kwargs):
        servico = self.get_object()
        ServicoService.soft_delete(servico)
        return Response(status=status.HTTP_204_NO_CONTENT)


@extend_schema(tags=["Serviços Públicos"])
class PublicServicosViewSet(
    ListModelMixin,
    RetrieveModelMixin,
    GenericViewSet,
):
    permission_classes = []
    authentication_classes = []
    serializer_class = ServicoPublicSerializer

    def get_queryset(self):
        return Servico.objects.filter(ativo=True).order_by("ordem_exibicao")
