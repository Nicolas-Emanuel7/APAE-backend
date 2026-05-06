from django.db.models import Q
from rest_framework.exceptions import ValidationError

from .models import User


class UserValidationService:

    @staticmethod
    def validate_email(email: str, ignore_user_id=None):

        queryset = User.objects.filter(
            email=email,
            is_active=True
        )

        if ignore_user_id:
            queryset = queryset.exclude(id=ignore_user_id)

        if queryset.exists():
            raise ValidationError({
                'email': 'Já existe um usuário ativo com este email.'
            })

    @staticmethod
    def validate_telefone(telefone: str, ignore_user_id=None):

        if not telefone:
            return

        queryset = User.objects.filter(
            telefone=telefone,
            is_active=True
        )

        if ignore_user_id:
            queryset = queryset.exclude(id=ignore_user_id)

        if queryset.exists():
            raise ValidationError({
                'telefone': 'Já existe um usuário ativo com este telefone.'
            })