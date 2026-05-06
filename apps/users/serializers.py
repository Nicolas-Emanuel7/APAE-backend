from django.contrib.auth.password_validation import validate_password

from rest_framework import serializers

from .models import User
from .services import UserValidationService


class AdminCreateUserSerializer(serializers.ModelSerializer):

    password = serializers.CharField(
        write_only=True
    )

    class Meta:

        model = User

        fields = [
            'id',
            'username',
            'email',
            'password',
            'nome_completo',
            'telefone',
        ]

        read_only_fields = [
            'id',
        ]

    def validate(self, attrs):

        UserValidationService.validate_email(
            attrs.get('email')
        )

        UserValidationService.validate_telefone(
            attrs.get('telefone')
        )

        return attrs

    def create(self, validated_data):

        password = validated_data.pop('password')

        user = User(**validated_data)

        user.is_active = True
        user.is_staff = True
        user.email_confirmado = False

        user.set_password(password)

        user.save()

        return user


class AdminUpdateUserSerializer(serializers.ModelSerializer):

    class Meta:

        model = User

        fields = [
            'username',
            'email',
            'nome_completo',
            'telefone',
        ]

    def validate(self, attrs):

        user = self.instance

        email = attrs.get('email')
        telefone = attrs.get('telefone')

        if email:
            UserValidationService.validate_email(
                email=email,
                ignore_user_id=user.id
            )

        if telefone:
            UserValidationService.validate_telefone(
                telefone=telefone,
                ignore_user_id=user.id
            )

        return attrs

    def update(self, instance, validated_data):

        old_email = instance.email
        new_email = validated_data.get('email')

        if new_email and new_email != old_email:
            instance.email_confirmado = False

        instance.username = validated_data.get(
            'username',
            instance.username
        )

        instance.email = validated_data.get(
            'email',
            instance.email
        )

        instance.nome_completo = validated_data.get(
            'nome_completo',
            instance.nome_completo
        )

        instance.telefone = validated_data.get(
            'telefone',
            instance.telefone
        )

        instance.save()

        return instance


class UserMeSerializer(serializers.ModelSerializer):

    class Meta:

        model = User

        fields = [
            'id',
            'username',
            'email',
            'nome_completo',
            'telefone',
            'email_confirmado',
            'is_staff',
            'is_active',
            'criado_em',
        ]


class UpdateMyDataSerializer(serializers.ModelSerializer):

    class Meta:

        model = User

        fields = [
            'username',
            'email',
            'nome_completo',
            'telefone',
        ]

    def validate(self, attrs):

        user = self.instance

        email = attrs.get('email')
        telefone = attrs.get('telefone')

        if email:
            UserValidationService.validate_email(
                email=email,
                ignore_user_id=user.id
            )

        if telefone:
            UserValidationService.validate_telefone(
                telefone=telefone,
                ignore_user_id=user.id
            )

        return attrs

    def update(self, instance, validated_data):

        old_email = instance.email
        new_email = validated_data.get('email')

        if new_email and new_email != old_email:
            instance.email_confirmado = False

        instance.username = validated_data.get(
            'username',
            instance.username
        )

        instance.email = validated_data.get(
            'email',
            instance.email
        )

        instance.nome_completo = validated_data.get(
            'nome_completo',
            instance.nome_completo
        )

        instance.telefone = validated_data.get(
            'telefone',
            instance.telefone
        )

        instance.save()

        return instance


class UpdatePasswordSerializer(serializers.Serializer):

    senha_atual = serializers.CharField()
    nova_senha = serializers.CharField()

    def validate(self, attrs):

        user = self.context['request'].user

        if not user.check_password(attrs['senha_atual']):
            raise serializers.ValidationError({
                'senha_atual': 'Senha atual incorreta.'
            })

        validate_password(attrs['nova_senha'])

        return attrs

    def save(self, **kwargs):

        user = self.context['request'].user

        user.set_password(
            self.validated_data['nova_senha']
        )

        user.save()

        return user