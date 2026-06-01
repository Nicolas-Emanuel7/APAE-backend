from rest_framework import serializers

from .models import Servico


class AdminCreateServicoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Servico
        fields = ["id", "titulo", "descricao", "imagem", "ordem_exibicao"]
        read_only_fields = ["id"]

    def create(self, validated_data):
        from .services import ServicoService

        return ServicoService.create(validated_data)


class AdminUpdateServicoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Servico
        fields = ["titulo", "descricao", "imagem", "ordem_exibicao"]

    def update(self, instance, validated_data):
        instance.titulo = validated_data.get("titulo", instance.titulo)
        instance.descricao = validated_data.get("descricao", instance.descricao)
        instance.imagem = validated_data.get("imagem", instance.imagem)
        instance.ordem_exibicao = validated_data.get(
            "ordem_exibicao", instance.ordem_exibicao
        )
        instance.save()
        return instance


class AdminRetrieveServicoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Servico
        fields = [
            "id",
            "titulo",
            "descricao",
            "imagem",
            "ordem_exibicao",
            "ativo",
            "criado_em",
            "atualizado_em",
        ]


class ServicoPublicSerializer(serializers.ModelSerializer):
    class Meta:
        model = Servico
        fields = ["id", "titulo", "descricao", "imagem", "ordem_exibicao"]
