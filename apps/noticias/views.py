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

from .models import Noticia
from .permissions import IsAdminUserCustom
from .serializers import (
    AdminCreateNoticiaSerializer,
    AdminRetrieveNoticiaSerializer,
    AdminUpdateNoticiaSerializer,
    NoticiaPublicSerializer,
)
from .services import NoticiaService


class AdminNoticiasViewSet(
    CreateModelMixin,
    RetrieveModelMixin,
    ListModelMixin,
    UpdateModelMixin,
    DestroyModelMixin,
    GenericViewSet,
):
    permission_classes = [IsAdminUserCustom]

    def get_queryset(self):
        return Noticia.objects.filter(ativo=True)

    def get_serializer_class(self):
        if self.action == "create":
            return AdminCreateNoticiaSerializer
        if self.action in ["update", "partial_update"]:
            return AdminUpdateNoticiaSerializer
        return AdminRetrieveNoticiaSerializer

    def destroy(self, request, *args, **kwargs):
        noticia = self.get_object()
        NoticiaService.soft_delete(noticia)
        return Response(status=status.HTTP_204_NO_CONTENT)


class PublicNoticiasViewSet(
    ListModelMixin,
    RetrieveModelMixin,
    GenericViewSet,
):
    permission_classes = []
    authentication_classes = []
    serializer_class = NoticiaPublicSerializer

    def get_queryset(self):
        return Noticia.objects.filter(ativo=True, publicada=True).order_by(
            "-publicado_em"
        )
