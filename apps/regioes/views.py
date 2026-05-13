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
        if self.action == 'create':
            return AdminCreateRegiaoSerializer
        if self.action in ['update', 'partial_update']:
            return AdminUpdateRegiaoSerializer
        return AdminRetrieveRegiaoSerializer

    def destroy(self, request, *args, **kwargs):
        regiao = self.get_object()
        RegiaoService.soft_delete(regiao)
        return Response(status=status.HTTP_204_NO_CONTENT)


class PublicRegioesViewSet(
    ListModelMixin,
    RetrieveModelMixin,
    GenericViewSet,
):
    permission_classes = []
    authentication_classes = []
    serializer_class = RegiaoPublicSerializer

    def get_queryset(self):
        return Regiao.objects.filter(ativo=True).order_by('ordem_exibicao')
