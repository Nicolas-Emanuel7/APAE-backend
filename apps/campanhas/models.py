from django.db import models


class Campanha(models.Model):
    titulo = models.CharField(max_length=255)
    descricao = models.TextField()
    imagem = models.ImageField(upload_to='campanhas/', blank=True, null=True)
    link_externo = models.CharField(max_length=500, blank=True, null=True)
    destaque = models.BooleanField(default=False)
    publicada = models.BooleanField(default=False)
    ativo = models.BooleanField(default=True)
    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-criado_em']

    def __str__(self) -> str:
        return str(self.titulo)
