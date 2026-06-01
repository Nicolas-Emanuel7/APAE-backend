from rest_framework import serializers

from .models import InformacaoInstitucional


class AdminCreateInformacaoSerializer(serializers.ModelSerializer):
    class Meta:
        model = InformacaoInstitucional
        fields = ["id", "chave", "titulo", "conteudo", "imagem"]
        read_only_fields = ["id"]

    def create(self, validated_data):
        from .services import InformacaoInstitucionalService

        return InformacaoInstitucionalService.create(validated_data)


class AdminUpdateInformacaoSerializer(serializers.ModelSerializer):
    class Meta:
        model = InformacaoInstitucional
        fields = ["chave", "titulo", "conteudo", "imagem"]

    def update(self, instance, validated_data):
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()
        return instance


class AdminRetrieveInformacaoSerializer(serializers.ModelSerializer):
    class Meta:
        model = InformacaoInstitucional
        fields = [
            "id",
            "chave",
            "titulo",
            "conteudo",
            "imagem",
            "ativo",
            "criado_em",
            "atualizado_em",
        ]


class InformacaoPublicSerializer(serializers.ModelSerializer):
    class Meta:
        model = InformacaoInstitucional
        fields = ["id", "chave", "titulo", "conteudo", "imagem"]
