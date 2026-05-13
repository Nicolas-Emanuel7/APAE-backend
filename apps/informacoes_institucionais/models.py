from django.db import models


class InformacaoInstitucional(models.Model):
    chave = models.CharField(max_length=100, unique=True)
    titulo = models.CharField(max_length=255)
    conteudo = models.TextField()
    imagem = models.ImageField(upload_to='institucional/', blank=True, null=True)
    ativo = models.BooleanField(default=True)
    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['chave']

    def __str__(self) -> str:
        return f'{self.chave} — {self.titulo}'
