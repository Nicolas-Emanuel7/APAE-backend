from rest_framework import serializers

from .models import Regiao


class AdminCreateRegiaoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Regiao
        fields = ["id", "nome", "estado", "descricao", "ordem_exibicao"]
        read_only_fields = ["id"]

    def create(self, validated_data):
        from .services import RegiaoService

        return RegiaoService.create(validated_data)


class AdminUpdateRegiaoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Regiao
        fields = ["nome", "estado", "descricao", "ordem_exibicao"]

    def update(self, instance, validated_data):
        instance.nome = validated_data.get("nome", instance.nome)
        instance.estado = validated_data.get("estado", instance.estado)
        instance.descricao = validated_data.get("descricao", instance.descricao)
        instance.ordem_exibicao = validated_data.get(
            "ordem_exibicao", instance.ordem_exibicao
        )
        instance.save()
        return instance


class AdminRetrieveRegiaoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Regiao
        fields = [
            "id",
            "nome",
            "estado",
            "descricao",
            "ordem_exibicao",
            "ativo",
            "criado_em",
            "atualizado_em",
        ]


class RegiaoPublicSerializer(serializers.ModelSerializer):
    class Meta:
        model = Regiao
        fields = ["id", "nome", "estado", "descricao", "ordem_exibicao"]
