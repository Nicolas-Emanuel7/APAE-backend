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

from .models import Campanha
from .permissions import IsAdminUserCustom
from .serializers import (
    AdminCreateCampanhaSerializer,
    AdminRetrieveCampanhaSerializer,
    AdminUpdateCampanhaSerializer,
    CampanhaPublicSerializer,
)
from .services import CampanhaService


@extend_schema(tags=["Campanhas Admin"])
class AdminCampanhasViewSet(
    CreateModelMixin,
    RetrieveModelMixin,
    ListModelMixin,
    UpdateModelMixin,
    DestroyModelMixin,
    GenericViewSet,
):
    permission_classes = [IsAdminUserCustom]

    def get_queryset(self):
        return Campanha.objects.filter(ativo=True)

    def get_serializer_class(self):
        if self.action == "create":
            return AdminCreateCampanhaSerializer
        if self.action in ["update", "partial_update"]:
            return AdminUpdateCampanhaSerializer
        return AdminRetrieveCampanhaSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        campanha = serializer.save()
        output = AdminRetrieveCampanhaSerializer(
            campanha, context=self.get_serializer_context()
        )
        return Response(output.data, status=status.HTTP_201_CREATED)

    def destroy(self, request, *args, **kwargs):
        campanha = self.get_object()
        CampanhaService.soft_delete(campanha)
        return Response(status=status.HTTP_204_NO_CONTENT)


@extend_schema(tags=["Campanhas Públicas"])
class PublicCampanhasViewSet(
    ListModelMixin,
    RetrieveModelMixin,
    GenericViewSet,
):
    permission_classes = []
    authentication_classes = []
    serializer_class = CampanhaPublicSerializer

    def get_queryset(self):
        return Campanha.objects.filter(ativo=True, publicada=True)
