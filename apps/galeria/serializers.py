from rest_framework import serializers

from .models import GaleriaImagem, GaleriaItem
from .services import GaleriaItemService

GALERIA_ITEM_CAMPOS_EDITAVEIS = [
    "titulo",
    "descricao",
    "data_evento",
    "tipo_evento",
    "capa",
    "destaque",
    "visivel_publicamente",
]


# --- GaleriaImagem ---


class GaleriaImagemAdminSerializer(serializers.ModelSerializer):
    class Meta:
        model = GaleriaImagem
        fields = [
            "id",
            "galeria_item",
            "imagem",
            "legenda",
            "ordem_exibicao",
            "ativo",
            "criado_em",
        ]


class GaleriaImagemPublicSerializer(serializers.ModelSerializer):
    class Meta:
        model = GaleriaImagem
        fields = ["id", "imagem", "legenda", "ordem_exibicao"]


class AdminUpdateGaleriaImagemSerializer(serializers.ModelSerializer):
    class Meta:
        model = GaleriaImagem
        fields = ["legenda", "ordem_exibicao"]

    def update(self, instance, validated_data):
        instance.legenda = validated_data.get("legenda", instance.legenda)
        instance.ordem_exibicao = validated_data.get(
            "ordem_exibicao", instance.ordem_exibicao
        )
        instance.save()
        return instance


class UploadGaleriaImagemSerializer(serializers.Serializer):
    imagens = serializers.ListField(
        child=serializers.ImageField(),
        allow_empty=False,
    )


class ReordenarItemSerializer(serializers.Serializer):
    id = serializers.IntegerField()
    ordem_exibicao = serializers.IntegerField()


class ReordenarGaleriaImagemSerializer(serializers.Serializer):
    ordens = serializers.ListField(
        child=ReordenarItemSerializer(),
        allow_empty=False,
    )


# --- GaleriaItem ---


class AdminCreateGaleriaItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = GaleriaItem
        fields = GALERIA_ITEM_CAMPOS_EDITAVEIS

    def create(self, validated_data):
        return GaleriaItemService.create(validated_data)


class AdminUpdateGaleriaItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = GaleriaItem
        fields = GALERIA_ITEM_CAMPOS_EDITAVEIS

    def update(self, instance, validated_data):
        for campo, valor in validated_data.items():
            setattr(instance, campo, valor)
        instance.save()
        return instance


class UploadCapaSerializer(serializers.Serializer):
    capa = serializers.ImageField()


class GaleriaItemAdminSerializer(serializers.ModelSerializer):
    imagens = GaleriaImagemAdminSerializer(many=True, read_only=True)

    class Meta:
        model = GaleriaItem
        fields = [
            "id",
            "titulo",
            "descricao",
            "data_evento",
            "tipo_evento",
            "capa",
            "destaque",
            "visivel_publicamente",
            "ativo",
            "criado_em",
            "atualizado_em",
            "imagens",
        ]


class GaleriaItemPublicSerializer(serializers.ModelSerializer):
    imagens = serializers.SerializerMethodField()

    class Meta:
        model = GaleriaItem
        fields = [
            "id",
            "titulo",
            "descricao",
            "data_evento",
            "tipo_evento",
            "capa",
            "destaque",
            "imagens",
        ]

    def get_imagens(self, obj):
        imagens = obj.imagens.filter(ativo=True).order_by("ordem_exibicao")
        return GaleriaImagemPublicSerializer(
            imagens, many=True, context=self.context
        ).data
