from rest_framework import serializers

from .models import CategoriaFinanceira, MovimentacaoFinanceira
from .services import CategoriaFinanceiraService, MovimentacaoFinanceiraService


class AdminCreateCategoriaFinanceiraSerializer(serializers.ModelSerializer):
    class Meta:
        model = CategoriaFinanceira
        fields = ["nome", "descricao", "tipo_movimentacao", "ordem_exibicao"]

    def create(self, validated_data):
        return CategoriaFinanceiraService.create(validated_data)


class AdminUpdateCategoriaFinanceiraSerializer(serializers.ModelSerializer):
    class Meta:
        model = CategoriaFinanceira
        fields = ["nome", "descricao", "tipo_movimentacao", "ordem_exibicao"]

    def update(self, instance, validated_data):
        instance.nome = validated_data.get("nome", instance.nome)
        instance.descricao = validated_data.get("descricao", instance.descricao)
        instance.tipo_movimentacao = validated_data.get(
            "tipo_movimentacao", instance.tipo_movimentacao
        )
        instance.ordem_exibicao = validated_data.get(
            "ordem_exibicao", instance.ordem_exibicao
        )
        instance.save()
        return instance


class AdminRetrieveCategoriaFinanceiraSerializer(serializers.ModelSerializer):
    class Meta:
        model = CategoriaFinanceira
        fields = [
            "id",
            "nome",
            "descricao",
            "tipo_movimentacao",
            "ordem_exibicao",
            "ativo",
            "criado_em",
            "atualizado_em",
        ]


class CategoriaFinanceiraPublicSerializer(serializers.ModelSerializer):
    class Meta:
        model = CategoriaFinanceira
        fields = ["id", "nome", "descricao", "tipo_movimentacao", "ordem_exibicao"]


class AdminCreateMovimentacaoFinanceiraSerializer(serializers.ModelSerializer):
    class Meta:
        model = MovimentacaoFinanceira
        fields = [
            "titulo",
            "descricao",
            "categoria",
            "tipo_movimentacao",
            "tipo_recurso",
            "valor_unitario",
            "quantidade",
            "unidade_medida",
            "data_movimentacao",
            "comprovante",
            "observacoes",
            "visivel_publicamente",
        ]

    def create(self, validated_data):
        return MovimentacaoFinanceiraService.create(validated_data)


class AdminUpdateMovimentacaoFinanceiraSerializer(serializers.ModelSerializer):
    class Meta:
        model = MovimentacaoFinanceira
        fields = [
            "titulo",
            "descricao",
            "categoria",
            "tipo_movimentacao",
            "tipo_recurso",
            "valor_unitario",
            "quantidade",
            "unidade_medida",
            "data_movimentacao",
            "comprovante",
            "observacoes",
            "visivel_publicamente",
        ]

    def update(self, instance, validated_data):
        return MovimentacaoFinanceiraService.update(instance, validated_data)


class UploadComprovanteSerializer(serializers.Serializer):
    comprovante = serializers.FileField()


class MovimentacaoFinanceiraAdminSerializer(serializers.ModelSerializer):
    class Meta:
        model = MovimentacaoFinanceira
        fields = [
            "id",
            "titulo",
            "descricao",
            "categoria",
            "tipo_movimentacao",
            "tipo_recurso",
            "valor_unitario",
            "quantidade",
            "valor_total",
            "unidade_medida",
            "data_movimentacao",
            "comprovante",
            "observacoes",
            "visivel_publicamente",
            "ativo",
            "criado_em",
            "atualizado_em",
        ]


class MovimentacaoFinanceiraPublicSerializer(serializers.ModelSerializer):
    tem_comprovante = serializers.SerializerMethodField()

    class Meta:
        model = MovimentacaoFinanceira
        fields = [
            "id",
            "titulo",
            "descricao",
            "categoria",
            "tipo_movimentacao",
            "tipo_recurso",
            "valor_unitario",
            "quantidade",
            "valor_total",
            "unidade_medida",
            "data_movimentacao",
            "observacoes",
            "tem_comprovante",
        ]

    def get_tem_comprovante(self, obj) -> bool:
        return bool(obj.comprovante)
