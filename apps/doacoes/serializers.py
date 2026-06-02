from rest_framework import serializers

from .models import ConfiguracaoPix, MeioDoacao, NecessidadeDoacao
from .services import (
    ConfiguracaoPixService,
    MeioDoacaoService,
    NecessidadeDoacaoService,
)

PIX_CAMPOS_EDITAVEIS = [
    "nome_recebedor",
    "banco",
    "chave_pix",
    "tipo_chave",
    "codigo_pix_copia_cola",
    "qr_code_imagem",
    "descricao",
]

MEIO_CAMPOS_EDITAVEIS = [
    "nome",
    "tipo",
    "descricao",
    "url_externa",
    "imagem",
    "ordem_exibicao",
]

NECESSIDADE_CAMPOS_EDITAVEIS = [
    "titulo",
    "descricao",
    "prioridade",
    "imagem",
]


# --- ConfiguracaoPix ---


class AdminCreateConfiguracaoPixSerializer(serializers.ModelSerializer):
    class Meta:
        model = ConfiguracaoPix
        fields = PIX_CAMPOS_EDITAVEIS

    def create(self, validated_data):
        return ConfiguracaoPixService.create(validated_data)


class AdminUpdateConfiguracaoPixSerializer(serializers.ModelSerializer):
    class Meta:
        model = ConfiguracaoPix
        fields = PIX_CAMPOS_EDITAVEIS

    def update(self, instance, validated_data):
        return ConfiguracaoPixService.update(instance, validated_data)


class UploadQrCodeSerializer(serializers.Serializer):
    qr_code_imagem = serializers.ImageField()


class ConfiguracaoPixAdminSerializer(serializers.ModelSerializer):
    class Meta:
        model = ConfiguracaoPix
        fields = [
            "id",
            "nome_recebedor",
            "banco",
            "chave_pix",
            "tipo_chave",
            "codigo_pix_copia_cola",
            "qr_code_imagem",
            "descricao",
            "ativo",
            "criado_em",
            "atualizado_em",
        ]


class ConfiguracaoPixPublicSerializer(serializers.ModelSerializer):
    class Meta:
        model = ConfiguracaoPix
        fields = [
            "id",
            "nome_recebedor",
            "banco",
            "chave_pix",
            "tipo_chave",
            "codigo_pix_copia_cola",
            "qr_code_imagem",
            "descricao",
        ]


# --- MeioDoacao ---


class AdminCreateMeioDoacaoSerializer(serializers.ModelSerializer):
    class Meta:
        model = MeioDoacao
        fields = MEIO_CAMPOS_EDITAVEIS

    def create(self, validated_data):
        return MeioDoacaoService.create(validated_data)


class AdminUpdateMeioDoacaoSerializer(serializers.ModelSerializer):
    class Meta:
        model = MeioDoacao
        fields = MEIO_CAMPOS_EDITAVEIS

    def update(self, instance, validated_data):
        for campo, valor in validated_data.items():
            setattr(instance, campo, valor)
        instance.save()
        return instance


class MeioDoacaoAdminSerializer(serializers.ModelSerializer):
    class Meta:
        model = MeioDoacao
        fields = [
            "id",
            "nome",
            "tipo",
            "descricao",
            "url_externa",
            "imagem",
            "ordem_exibicao",
            "ativo",
            "criado_em",
            "atualizado_em",
        ]


class MeioDoacaoPublicSerializer(serializers.ModelSerializer):
    class Meta:
        model = MeioDoacao
        fields = [
            "id",
            "nome",
            "tipo",
            "descricao",
            "url_externa",
            "imagem",
            "ordem_exibicao",
        ]


# --- NecessidadeDoacao ---


class AdminCreateNecessidadeDoacaoSerializer(serializers.ModelSerializer):
    class Meta:
        model = NecessidadeDoacao
        fields = NECESSIDADE_CAMPOS_EDITAVEIS

    def create(self, validated_data):
        return NecessidadeDoacaoService.create(validated_data)


class AdminUpdateNecessidadeDoacaoSerializer(serializers.ModelSerializer):
    class Meta:
        model = NecessidadeDoacao
        fields = NECESSIDADE_CAMPOS_EDITAVEIS

    def update(self, instance, validated_data):
        for campo, valor in validated_data.items():
            setattr(instance, campo, valor)
        instance.save()
        return instance


class NecessidadeDoacaoAdminSerializer(serializers.ModelSerializer):
    class Meta:
        model = NecessidadeDoacao
        fields = [
            "id",
            "titulo",
            "descricao",
            "prioridade",
            "imagem",
            "ativo",
            "criado_em",
            "atualizado_em",
        ]


class NecessidadeDoacaoPublicSerializer(serializers.ModelSerializer):
    class Meta:
        model = NecessidadeDoacao
        fields = [
            "id",
            "titulo",
            "descricao",
            "prioridade",
            "imagem",
        ]
