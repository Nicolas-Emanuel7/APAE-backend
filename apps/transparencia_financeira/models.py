from django.db import models

# Centraliza o diretorio de upload. Mantido como constante para evitar paths
# hardcoded espalhados e facilitar futura migracao para storage S3.
TRANSPARENCIA_FINANCEIRA_UPLOAD_DIR = "transparencia-financeira/"


class TipoMovimentacaoChoices(models.TextChoices):
    RECEITA = "RECEITA", "Receita"
    DESPESA = "DESPESA", "Despesa"


class TipoRecursoChoices(models.TextChoices):
    FINANCEIRO = "FINANCEIRO", "Financeiro"
    MATERIAL = "MATERIAL", "Material"
    SERVICO = "SERVICO", "Servico"


class CategoriaFinanceira(models.Model):
    nome = models.CharField(max_length=255)
    descricao = models.TextField(blank=True, null=True)
    tipo_movimentacao = models.CharField(
        max_length=20,
        choices=TipoMovimentacaoChoices.choices,
    )
    ordem_exibicao = models.IntegerField(default=0)
    ativo = models.BooleanField(default=True)
    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["ordem_exibicao"]

    def __str__(self):
        return str(self.nome)


class MovimentacaoFinanceira(models.Model):
    titulo = models.CharField(max_length=255)
    descricao = models.TextField(blank=True, null=True)
    categoria = models.ForeignKey(
        CategoriaFinanceira,
        on_delete=models.PROTECT,
        related_name="movimentacoes",
    )
    tipo_movimentacao = models.CharField(
        max_length=20,
        choices=TipoMovimentacaoChoices.choices,
    )
    tipo_recurso = models.CharField(
        max_length=20,
        choices=TipoRecursoChoices.choices,
    )
    valor_unitario = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        blank=True,
        null=True,
    )
    quantidade = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        blank=True,
        null=True,
    )
    valor_total = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        blank=True,
        null=True,
    )
    unidade_medida = models.CharField(max_length=50, blank=True, null=True)
    data_movimentacao = models.DateField()
    comprovante = models.FileField(
        upload_to=TRANSPARENCIA_FINANCEIRA_UPLOAD_DIR,
        blank=True,
        null=True,
    )
    observacoes = models.TextField(blank=True, null=True)
    visivel_publicamente = models.BooleanField(default=True)
    ativo = models.BooleanField(default=True)
    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-data_movimentacao", "titulo"]

    def __str__(self):
        return str(self.titulo)
