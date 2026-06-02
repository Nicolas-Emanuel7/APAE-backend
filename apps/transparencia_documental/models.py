from django.db import models

# Centraliza o diretorio de upload. Mantido como constante para evitar paths
# hardcoded espalhados e facilitar futura migracao para storage S3.
TRANSPARENCIA_UPLOAD_DIR = "transparencia/"


class TipoDocumentoChoices(models.TextChoices):
    PDF = "PDF", "PDF"
    ARQUIVO = "ARQUIVO", "Arquivo"
    LINK = "LINK", "Link externo"


class TransparenciaCategoria(models.Model):
    nome = models.CharField(max_length=255)
    descricao = models.TextField(blank=True, null=True)
    ordem_exibicao = models.IntegerField(default=0)
    ativo = models.BooleanField(default=True)
    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["ordem_exibicao"]

    def __str__(self):
        return str(self.nome)


class TransparenciaDocumento(models.Model):
    titulo = models.CharField(max_length=255)
    descricao = models.TextField(blank=True, null=True)
    categoria = models.ForeignKey(
        TransparenciaCategoria,
        on_delete=models.PROTECT,
        related_name="documentos",
    )
    tipo_documento = models.CharField(
        max_length=20,
        choices=TipoDocumentoChoices.choices,
    )
    arquivo = models.FileField(
        upload_to=TRANSPARENCIA_UPLOAD_DIR,
        blank=True,
        null=True,
    )
    url_link = models.URLField(blank=True, null=True)
    data_referencia = models.DateField(blank=True, null=True)
    visivel_publicamente = models.BooleanField(default=True)
    ativo = models.BooleanField(default=True)
    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-data_referencia", "titulo"]

    def __str__(self):
        return str(self.titulo)
