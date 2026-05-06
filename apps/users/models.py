from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):

    email = models.EmailField(
        unique=True
    )

    nome_completo = models.CharField(
        max_length=255
    )

    telefone = models.CharField(
        max_length=20,
        blank=True,
        null=True
    )

    email_confirmado = models.BooleanField(
        default=False
    )

    criado_em = models.DateTimeField(
        auto_now_add=True
    )

    atualizado_em = models.DateTimeField(
        auto_now=True
    )

    def __str__(self) -> str:
        return str(self.username)