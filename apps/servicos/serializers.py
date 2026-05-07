from rest_framework import serializers

from .models import Servico


class AdminCreateServicoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Servico
        fields = ['id', 'titulo', 'descricao', 'imagem', 'ordem_exibicao', 'ativo', 'criado_em', 'atualizado_em']
        read_only_fields = ['id', 'ativo', 'criado_em', 'atualizado_em']


class AdminUpdateServicoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Servico
        fields = ['titulo', 'descricao', 'imagem', 'ordem_exibicao']


class ServicoPublicSerializer(serializers.ModelSerializer):
    class Meta:
        model = Servico
        fields = ['id', 'titulo', 'descricao', 'imagem', 'ordem_exibicao']
