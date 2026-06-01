from rest_framework import serializers

from .models import Cargo, Colaborador


class AdminCadastrarFuncionarioSerializer(serializers.ModelSerializer):
    class Meta:
        model = Colaborador
        fields = [
            "id",
            "nome",
            "documento",
            "telefone",
            "email",
            "cargo",
            "foto",
            "descricao",
            "data_entrada",
        ]
        read_only_fields = ["id"]

    def validate_cargo(self, value):
        if value == Cargo.VOLUNTARIO:
            raise serializers.ValidationError(
                "Funcionários não podem ter cargo VOLUNTARIO."
            )
        return value


class AdminCadastrarVoluntarioSerializer(serializers.ModelSerializer):
    class Meta:
        model = Colaborador
        fields = [
            "id",
            "nome",
            "documento",
            "telefone",
            "email",
            "foto",
            "descricao",
            "data_entrada",
        ]
        read_only_fields = ["id"]


class AdminAtualizarFuncionarioSerializer(serializers.ModelSerializer):
    class Meta:
        model = Colaborador
        fields = [
            "nome",
            "documento",
            "telefone",
            "email",
            "cargo",
            "foto",
            "descricao",
            "data_entrada",
        ]

    def validate_cargo(self, value):
        if value == Cargo.VOLUNTARIO:
            raise serializers.ValidationError(
                "Funcionários não podem ter cargo VOLUNTARIO."
            )
        return value


class AdminAtualizarVoluntarioSerializer(serializers.ModelSerializer):
    class Meta:
        model = Colaborador
        fields = [
            "nome",
            "documento",
            "telefone",
            "email",
            "foto",
            "descricao",
            "data_entrada",
        ]


class AdminPromoverVoluntarioSerializer(serializers.Serializer):
    cargo = serializers.ChoiceField(
        choices=[c for c in Cargo.choices if c[0] != Cargo.VOLUNTARIO]
    )


class AdminRegistrarSaidaSerializer(serializers.Serializer):
    data_saida = serializers.DateField()


class AdminRetrieveColaboradorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Colaborador
        fields = [
            "id",
            "nome",
            "documento",
            "telefone",
            "email",
            "cargo",
            "tipo_colaborador",
            "foto",
            "descricao",
            "ativo",
            "trabalhando_atualmente",
            "data_entrada",
            "data_saida",
            "criado_em",
            "atualizado_em",
        ]


class ColaboradorPublicSerializer(serializers.ModelSerializer):
    class Meta:
        model = Colaborador
        fields = ["id", "nome", "cargo", "tipo_colaborador", "foto", "descricao"]
