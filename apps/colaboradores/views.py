from drf_spectacular.utils import extend_schema
from rest_framework import status
from rest_framework.decorators import action
from rest_framework.mixins import DestroyModelMixin, ListModelMixin, RetrieveModelMixin
from rest_framework.response import Response
from rest_framework.viewsets import GenericViewSet

from .models import Colaborador, TipoColaborador
from .permissions import IsAdminUserCustom
from .serializers import (
    AdminAtualizarFuncionarioSerializer,
    AdminAtualizarVoluntarioSerializer,
    AdminCadastrarFuncionarioSerializer,
    AdminCadastrarVoluntarioSerializer,
    AdminPromoverVoluntarioSerializer,
    AdminRegistrarSaidaSerializer,
    AdminRetrieveColaboradorSerializer,
    ColaboradorPublicSerializer,
)
from .services import ColaboradorService


@extend_schema(tags=["Colaboradores Admin"])
class AdminColaboradoresViewSet(
    ListModelMixin,
    RetrieveModelMixin,
    DestroyModelMixin,
    GenericViewSet,
):
    permission_classes = [IsAdminUserCustom]

    def get_queryset(self):
        return Colaborador.objects.filter(ativo=True)

    def get_serializer_class(self):
        action_serializer_map = {
            "cadastrar_funcionario": AdminCadastrarFuncionarioSerializer,
            "cadastrar_voluntario": AdminCadastrarVoluntarioSerializer,
            "atualizar_funcionario": AdminAtualizarFuncionarioSerializer,
            "atualizar_voluntario": AdminAtualizarVoluntarioSerializer,
            "promover_voluntario": AdminPromoverVoluntarioSerializer,
            "registrar_saida": AdminRegistrarSaidaSerializer,
        }
        return action_serializer_map.get(
            self.action, AdminRetrieveColaboradorSerializer
        )

    def destroy(self, request, *args, **kwargs):
        colaborador = self.get_object()
        ColaboradorService.soft_delete(colaborador)
        return Response(status=status.HTTP_204_NO_CONTENT)

    @action(detail=False, methods=["post"], url_path="cadastrar-funcionario")
    def cadastrar_funcionario(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        colaborador = ColaboradorService.cadastrar_funcionario(
            serializer.validated_data
        )
        return Response(
            AdminRetrieveColaboradorSerializer(colaborador).data,
            status=status.HTTP_201_CREATED,
        )

    @action(detail=False, methods=["post"], url_path="cadastrar-voluntario")
    def cadastrar_voluntario(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        colaborador = ColaboradorService.cadastrar_voluntario(serializer.validated_data)
        return Response(
            AdminRetrieveColaboradorSerializer(colaborador).data,
            status=status.HTTP_201_CREATED,
        )

    @action(detail=True, methods=["patch"], url_path="atualizar-funcionario")
    def atualizar_funcionario(self, request, pk=None):
        colaborador = self.get_object()
        serializer = self.get_serializer(colaborador, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        colaborador = ColaboradorService.atualizar(
            colaborador, serializer.validated_data
        )
        return Response(AdminRetrieveColaboradorSerializer(colaborador).data)

    @action(detail=True, methods=["patch"], url_path="atualizar-voluntario")
    def atualizar_voluntario(self, request, pk=None):
        colaborador = self.get_object()
        serializer = self.get_serializer(colaborador, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        colaborador = ColaboradorService.atualizar(
            colaborador, serializer.validated_data
        )
        return Response(AdminRetrieveColaboradorSerializer(colaborador).data)

    @action(detail=True, methods=["patch"], url_path="promover-voluntario")
    def promover_voluntario(self, request, pk=None):
        colaborador = self.get_object()
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        colaborador = ColaboradorService.promover_voluntario(
            colaborador, serializer.validated_data["cargo"]
        )
        return Response(AdminRetrieveColaboradorSerializer(colaborador).data)

    @action(detail=True, methods=["patch"], url_path="registrar-saida")
    def registrar_saida(self, request, pk=None):
        colaborador = self.get_object()
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        colaborador = ColaboradorService.registrar_saida(
            colaborador, serializer.validated_data["data_saida"]
        )
        return Response(AdminRetrieveColaboradorSerializer(colaborador).data)


@extend_schema(tags=["Colaboradores Públicos"])
class PublicColaboradoresViewSet(GenericViewSet):
    permission_classes = []
    authentication_classes = []
    serializer_class = ColaboradorPublicSerializer

    def get_queryset(self):
        return Colaborador.objects.filter(ativo=True, trabalhando_atualmente=True)

    @action(detail=False, methods=["get"], url_path="funcionarios")
    def funcionarios(self, request):
        qs = self.get_queryset().filter(tipo_colaborador=TipoColaborador.FUNCIONARIO)
        serializer = self.get_serializer(qs, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=["get"], url_path="voluntarios")
    def voluntarios(self, request):
        qs = self.get_queryset().filter(tipo_colaborador=TipoColaborador.VOLUNTARIO)
        serializer = self.get_serializer(qs, many=True)
        return Response(serializer.data)
