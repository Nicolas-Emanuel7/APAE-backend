from django.db import models


class TipoColaborador(models.TextChoices):
    FUNCIONARIO = "FUNCIONARIO", "Funcionário"
    VOLUNTARIO = "VOLUNTARIO", "Voluntário"


class Cargo(models.TextChoices):
    PSICOLOGO = "PSICOLOGO", "Psicólogo"
    FONOAUDIOLOGO = "FONOAUDIOLOGO", "Fonoaudiólogo"
    ASSISTENTE_SOCIAL = "ASSISTENTE_SOCIAL", "Assistente Social"
    PEDAGOGO = "PEDAGOGO", "Pedagogo"
    COORDENADOR = "COORDENADOR", "Coordenador"
    ADMINISTRATIVO = "ADMINISTRATIVO", "Administrativo"
    VOLUNTARIO = "VOLUNTARIO", "Voluntário"


class Colaborador(models.Model):
    nome = models.CharField(max_length=255)
    documento = models.CharField(max_length=50)
    telefone = models.CharField(max_length=20)
    email = models.EmailField()
    cargo = models.CharField(max_length=50, choices=Cargo.choices)
    tipo_colaborador = models.CharField(max_length=20, choices=TipoColaborador.choices)
    foto = models.ImageField(upload_to="colaboradores/", blank=True, null=True)
    descricao = models.TextField(blank=True, null=True)
    ativo = models.BooleanField(default=True)
    trabalhando_atualmente = models.BooleanField(default=True)
    data_entrada = models.DateField()
    data_saida = models.DateField(blank=True, null=True)
    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["nome"]

    def __str__(self) -> str:
        return f"{self.nome} — {self.get_cargo_display()}"
