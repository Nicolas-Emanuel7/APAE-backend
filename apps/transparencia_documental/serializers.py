from rest_framework import serializers

from .models import TransparenciaCategoria, TransparenciaDocumento
from .services import TransparenciaDocumentoService


class AdminCreateCategoriaSerializer(serializers.ModelSerializer):
    class Meta:
        model = TransparenciaCategoria
        fields = ["id", "nome", "descricao", "ordem_exibicao"]
        read_only_fields = ["id"]

    def create(self, validated_data):
        from .services import TransparenciaCategoriaService

        return TransparenciaCategoriaService.create(validated_data)


class AdminUpdateCategoriaSerializer(serializers.ModelSerializer):
    class Meta:
        model = TransparenciaCategoria
        fields = ["nome", "descricao", "ordem_exibicao"]

    def update(self, instance, validated_data):
        instance.nome = validated_data.get("nome", instance.nome)
        instance.descricao = validated_data.get("descricao", instance.descricao)
        instance.ordem_exibicao = validated_data.get(
            "ordem_exibicao", instance.ordem_exibicao
        )
        instance.save()
        return instance


class AdminRetrieveCategoriaSerializer(serializers.ModelSerializer):
    class Meta:
        model = TransparenciaCategoria
        fields = [
            "id",
            "nome",
            "descricao",
            "ordem_exibicao",
            "ativo",
            "criado_em",
            "atualizado_em",
        ]


class CategoriaPublicSerializer(serializers.ModelSerializer):
    class Meta:
        model = TransparenciaCategoria
        fields = ["id", "nome", "descricao", "ordem_exibicao"]


class AdminCreateDocumentoSerializer(serializers.ModelSerializer):
    class Meta:
        model = TransparenciaDocumento
        fields = [
            "id",
            "titulo",
            "descricao",
            "categoria",
            "tipo_documento",
            "arquivo",
            "url_link",
            "data_referencia",
            "visivel_publicamente",
        ]
        read_only_fields = ["id"]

    def validate(self, attrs):
        TransparenciaDocumentoService.validar_tipo_documento(
            attrs.get("tipo_documento"),
            attrs.get("arquivo"),
            attrs.get("url_link"),
        )
        return attrs

    def create(self, validated_data):
        return TransparenciaDocumentoService.create(validated_data)


class AdminUpdateDocumentoSerializer(serializers.ModelSerializer):
    class Meta:
        model = TransparenciaDocumento
        fields = [
            "titulo",
            "descricao",
            "categoria",
            "tipo_documento",
            "arquivo",
            "url_link",
            "data_referencia",
            "visivel_publicamente",
        ]

    def update(self, instance, validated_data):
        return TransparenciaDocumentoService.update(instance, validated_data)


class DocumentoAdminSerializer(serializers.ModelSerializer):
    class Meta:
        model = TransparenciaDocumento
        fields = [
            "id",
            "titulo",
            "descricao",
            "categoria",
            "tipo_documento",
            "arquivo",
            "url_link",
            "data_referencia",
            "visivel_publicamente",
            "ativo",
            "criado_em",
            "atualizado_em",
        ]


class DocumentoPublicSerializer(serializers.ModelSerializer):
    class Meta:
        model = TransparenciaDocumento
        fields = [
            "id",
            "titulo",
            "descricao",
            "categoria",
            "tipo_documento",
            "data_referencia",
        ]
