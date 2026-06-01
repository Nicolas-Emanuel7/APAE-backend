from django.db import models


class Noticia(models.Model):
    titulo = models.CharField(max_length=255)
    resumo = models.CharField(max_length=500)
    conteudo = models.TextField()
    imagem_capa = models.ImageField(upload_to="noticias/", blank=True, null=True)
    publicada = models.BooleanField(default=False)
    destaque = models.BooleanField(default=False)
    ativo = models.BooleanField(default=True)
    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)
    publicado_em = models.DateTimeField(blank=True, null=True)

    class Meta:
        ordering = ["-publicado_em"]

    def __str__(self) -> str:
        return str(self.titulo)
