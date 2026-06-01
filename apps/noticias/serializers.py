from rest_framework import serializers

from .models import Noticia


class AdminCreateNoticiaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Noticia
        fields = [
            "id",
            "titulo",
            "resumo",
            "conteudo",
            "imagem_capa",
            "publicada",
            "destaque",
        ]
        read_only_fields = ["id"]

    def create(self, validated_data):
        from .services import NoticiaService

        return NoticiaService.create(validated_data)


class AdminUpdateNoticiaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Noticia
        fields = [
            "titulo",
            "resumo",
            "conteudo",
            "imagem_capa",
            "publicada",
            "destaque",
        ]

    def update(self, instance, validated_data):
        from .services import NoticiaService

        return NoticiaService.update(instance, validated_data)


class AdminRetrieveNoticiaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Noticia
        fields = [
            "id",
            "titulo",
            "resumo",
            "conteudo",
            "imagem_capa",
            "publicada",
            "destaque",
            "ativo",
            "criado_em",
            "atualizado_em",
            "publicado_em",
        ]


class NoticiaPublicSerializer(serializers.ModelSerializer):
    class Meta:
        model = Noticia
        fields = [
            "id",
            "titulo",
            "resumo",
            "conteudo",
            "imagem_capa",
            "destaque",
            "publicado_em",
        ]
