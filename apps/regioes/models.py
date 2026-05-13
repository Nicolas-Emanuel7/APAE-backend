from django.db import models


class Regiao(models.Model):
    nome = models.CharField(max_length=255)
    estado = models.CharField(max_length=255)
    descricao = models.TextField(blank=True, null=True)
    ordem_exibicao = models.IntegerField(default=0)
    ativo = models.BooleanField(default=True)
    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['ordem_exibicao']

    def __str__(self) -> str:
        return f'{self.nome} - {self.estado}'
