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

    def destroy(self, request, *args, **kwargs):
        servico = self.get_object()
        ServicoService.soft_delete(servico)
        return Response(status=status.HTTP_204_NO_CONTENT)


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
