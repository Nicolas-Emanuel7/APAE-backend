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

from .models import InformacaoInstitucional
from .permissions import IsAdminUserCustom
from .serializers import (
    AdminCreateInformacaoSerializer,
    AdminRetrieveInformacaoSerializer,
    AdminUpdateInformacaoSerializer,
    InformacaoPublicSerializer,
)
from .services import InformacaoInstitucionalService


class AdminInformacoesViewSet(
    CreateModelMixin,
    RetrieveModelMixin,
    ListModelMixin,
    UpdateModelMixin,
    DestroyModelMixin,
    GenericViewSet,
):
    permission_classes = [IsAdminUserCustom]

    def get_queryset(self):
        return InformacaoInstitucional.objects.filter(ativo=True)

    def get_serializer_class(self):
        if self.action == 'create':
            return AdminCreateInformacaoSerializer
        if self.action in ['update', 'partial_update']:
            return AdminUpdateInformacaoSerializer
        return AdminRetrieveInformacaoSerializer

    def destroy(self, request, *args, **kwargs):
        informacao = self.get_object()
        InformacaoInstitucionalService.soft_delete(informacao)
        return Response(status=status.HTTP_204_NO_CONTENT)


class PublicInformacoesViewSet(
    ListModelMixin,
    RetrieveModelMixin,
    GenericViewSet,
):
    permission_classes = []
    authentication_classes = []
    serializer_class = InformacaoPublicSerializer

    def get_queryset(self):
        return InformacaoInstitucional.objects.filter(ativo=True)
