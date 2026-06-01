from rest_framework import serializers

from .models import Campanha


class AdminCreateCampanhaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Campanha
        fields = [
            "id",
            "titulo",
            "descricao",
            "imagem",
            "link_externo",
            "destaque",
            "publicada",
        ]
        read_only_fields = ["id"]

    def create(self, validated_data):
        from .services import CampanhaService

        return CampanhaService.create(validated_data)


class AdminUpdateCampanhaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Campanha
        fields = [
            "titulo",
            "descricao",
            "imagem",
            "link_externo",
            "destaque",
            "publicada",
        ]

    def update(self, instance, validated_data):
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()
        return instance


class AdminRetrieveCampanhaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Campanha
        fields = [
            "id",
            "titulo",
            "descricao",
            "imagem",
            "link_externo",
            "destaque",
            "publicada",
            "ativo",
            "criado_em",
            "atualizado_em",
        ]


class CampanhaPublicSerializer(serializers.ModelSerializer):
    class Meta:
        model = Campanha
        fields = ["id", "titulo", "descricao", "imagem", "link_externo", "destaque"]
