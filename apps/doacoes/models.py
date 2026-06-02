from django.db import models

# Centraliza os diretorios de upload. Mantidos como constantes para evitar
# paths hardcoded espalhados e facilitar futura migracao para storage S3.
DOACOES_PIX_UPLOAD_DIR = "doacoes/pix/"
DOACOES_MEIOS_UPLOAD_DIR = "doacoes/meios/"
DOACOES_NECESSIDADES_UPLOAD_DIR = "doacoes/necessidades/"


class TipoChaveChoices(models.TextChoices):
    CPF = "CPF", "CPF"
    EMAIL = "EMAIL", "Email"
    TELEFONE = "TELEFONE", "Telefone"
    ALEATORIA = "ALEATORIA", "Aleatoria"


class TipoMeioDoacaoChoices(models.TextChoices):
    CONTA_BANCARIA = "CONTA_BANCARIA", "Conta bancaria"
    LINK_EXTERNO = "LINK_EXTERNO", "Link externo"
    NOTA_POTIGUAR = "NOTA_POTIGUAR", "Nota Potiguar"
    DOACAO_MATERIAL = "DOACAO_MATERIAL", "Doacao material"
    VOLUNTARIADO = "VOLUNTARIADO", "Voluntariado"
    OUTRO = "OUTRO", "Outro"


class PrioridadeChoices(models.TextChoices):
    BAIXA = "BAIXA", "Baixa"
    MEDIA = "MEDIA", "Media"
    ALTA = "ALTA", "Alta"
    URGENTE = "URGENTE", "Urgente"


class ConfiguracaoPix(models.Model):
    nome_recebedor = models.CharField(max_length=255)
    banco = models.CharField(max_length=255)
    chave_pix = models.CharField(max_length=255)
    tipo_chave = models.CharField(
        max_length=20,
        choices=TipoChaveChoices.choices,
    )
    codigo_pix_copia_cola = models.TextField()
    qr_code_imagem = models.ImageField(
        upload_to=DOACOES_PIX_UPLOAD_DIR,
        blank=True,
        null=True,
    )
    descricao = models.TextField(blank=True, null=True)
    ativo = models.BooleanField(default=True)
    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)

    def __str__(self):
        return str(self.nome_recebedor)


class MeioDoacao(models.Model):
    nome = models.CharField(max_length=255)
    tipo = models.CharField(
        max_length=20,
        choices=TipoMeioDoacaoChoices.choices,
    )
    descricao = models.TextField()
    url_externa = models.URLField(blank=True, null=True)
    imagem = models.ImageField(
        upload_to=DOACOES_MEIOS_UPLOAD_DIR,
        blank=True,
        null=True,
    )
    ordem_exibicao = models.IntegerField(default=0)
    ativo = models.BooleanField(default=True)
    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["ordem_exibicao"]

    def __str__(self):
        return str(self.nome)


class NecessidadeDoacao(models.Model):
    titulo = models.CharField(max_length=255)
    descricao = models.TextField()
    prioridade = models.CharField(
        max_length=20,
        choices=PrioridadeChoices.choices,
    )
    imagem = models.ImageField(
        upload_to=DOACOES_NECESSIDADES_UPLOAD_DIR,
        blank=True,
        null=True,
    )
    ativo = models.BooleanField(default=True)
    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-criado_em"]

    def __str__(self):
        return str(self.titulo)
