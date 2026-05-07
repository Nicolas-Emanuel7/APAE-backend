from rest_framework import mixins
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.viewsets import GenericViewSet
from rest_framework import status

from .models import Servico
from .permissions import IsAdminUserCustom
from .serializers import (
    AdminCreateServicoSerializer,
    AdminUpdateServicoSerializer,
    ServicoPublicSerializer,
)


class AdminServicosViewSet(
    mixins.CreateModelMixin,
    mixins.RetrieveModelMixin,
    mixins.UpdateModelMixin,
    mixins.DestroyModelMixin,
    mixins.ListModelMixin,
    GenericViewSet,
):
    permission_classes = [IsAdminUserCustom]
    http_method_names = ['get', 'post', 'patch', 'delete']

    def get_queryset(self):
        return Servico.objects.filter(ativo=True)

    def get_serializer_class(self):
        if self.action in ['update', 'partial_update']:
            return AdminUpdateServicoSerializer
        return AdminCreateServicoSerializer

    def destroy(self, request, *args, **kwargs):
        servico = self.get_object()
        servico.ativo = False
        servico.save()
        return Response(status=status.HTTP_204_NO_CONTENT)


class PublicServicosViewSet(
    mixins.RetrieveModelMixin,
    mixins.ListModelMixin,
    GenericViewSet,
):
    permission_classes = [AllowAny]
    serializer_class = ServicoPublicSerializer

    def get_queryset(self):
        return Servico.objects.filter(ativo=True).order_by('ordem_exibicao')
