from django.db import models

# Centraliza os diretorios de upload. Mantidos como constantes para evitar
# paths hardcoded espalhados e facilitar futura migracao para storage S3.
GALERIA_CAPAS_UPLOAD_DIR = "galeria/capas/"
GALERIA_IMAGENS_UPLOAD_DIR = "galeria/imagens/"


class TipoEventoChoices(models.TextChoices):
    EVENTO = "EVENTO", "Evento"
    OFICINA = "OFICINA", "Oficina"
    CAMPANHA = "CAMPANHA", "Campanha"
    COMEMORACAO = "COMEMORACAO", "Comemoracao"
    CONQUISTA = "CONQUISTA", "Conquista"
    PROJETO = "PROJETO", "Projeto"
    OUTRO = "OUTRO", "Outro"


class GaleriaItem(models.Model):
    titulo = models.CharField(max_length=255)
    descricao = models.TextField(blank=True, null=True)
    data_evento = models.DateField()
    tipo_evento = models.CharField(
        max_length=20,
        choices=TipoEventoChoices.choices,
    )
    capa = models.ImageField(
        upload_to=GALERIA_CAPAS_UPLOAD_DIR,
        blank=True,
        null=True,
    )
    destaque = models.BooleanField(default=False)
    visivel_publicamente = models.BooleanField(default=True)
    ativo = models.BooleanField(default=True)
    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-data_evento", "titulo"]

    def __str__(self):
        return str(self.titulo)


class GaleriaImagem(models.Model):
    galeria_item = models.ForeignKey(
        GaleriaItem,
        on_delete=models.CASCADE,
        related_name="imagens",
    )
    imagem = models.ImageField(upload_to=GALERIA_IMAGENS_UPLOAD_DIR)
    legenda = models.TextField(blank=True, null=True)
    ordem_exibicao = models.IntegerField(default=0)
    ativo = models.BooleanField(default=True)
    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["ordem_exibicao"]

    def __str__(self):
        return f"{self.galeria_item} - {self.ordem_exibicao}"
