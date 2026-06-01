from rest_framework.exceptions import ValidationError

from .models import Cargo, Colaborador, TipoColaborador


class ColaboradorValidationService:

    @staticmethod
    def validate_email(email: str, ignore_id=None) -> None:
        qs = Colaborador.objects.filter(email=email, ativo=True)
        if ignore_id:
            qs = qs.exclude(id=ignore_id)
        if qs.exists():
            raise ValidationError(
                {"email": "Já existe um colaborador ativo com este email."}
            )

    @staticmethod
    def validate_documento(documento: str, ignore_id=None) -> None:
        qs = Colaborador.objects.filter(documento=documento, ativo=True)
        if ignore_id:
            qs = qs.exclude(id=ignore_id)
        if qs.exists():
            raise ValidationError(
                {"documento": "Já existe um colaborador ativo com este documento."}
            )

    @staticmethod
    def validate_telefone(telefone: str, ignore_id=None) -> None:
        qs = Colaborador.objects.filter(telefone=telefone, ativo=True)
        if ignore_id:
            qs = qs.exclude(id=ignore_id)
        if qs.exists():
            raise ValidationError(
                {"telefone": "Já existe um colaborador ativo com este telefone."}
            )


class ColaboradorService:

    @staticmethod
    def cadastrar_funcionario(validated_data: dict) -> Colaborador:
        ColaboradorValidationService.validate_email(validated_data["email"])
        ColaboradorValidationService.validate_documento(validated_data["documento"])
        ColaboradorValidationService.validate_telefone(validated_data["telefone"])
        validated_data["tipo_colaborador"] = TipoColaborador.FUNCIONARIO
        validated_data["ativo"] = True
        validated_data["trabalhando_atualmente"] = True
        validated_data["data_saida"] = None
        return Colaborador.objects.create(**validated_data)

    @staticmethod
    def cadastrar_voluntario(validated_data: dict) -> Colaborador:
        ColaboradorValidationService.validate_email(validated_data["email"])
        ColaboradorValidationService.validate_documento(validated_data["documento"])
        ColaboradorValidationService.validate_telefone(validated_data["telefone"])
        validated_data["tipo_colaborador"] = TipoColaborador.VOLUNTARIO
        validated_data["cargo"] = Cargo.VOLUNTARIO
        validated_data["ativo"] = True
        validated_data["trabalhando_atualmente"] = True
        validated_data["data_saida"] = None
        return Colaborador.objects.create(**validated_data)

    @staticmethod
    def atualizar(
        instance: Colaborador, validated_data: dict, ignore_id=None
    ) -> Colaborador:
        if "email" in validated_data:
            ColaboradorValidationService.validate_email(
                validated_data["email"], ignore_id=instance.id
            )
        if "documento" in validated_data:
            ColaboradorValidationService.validate_documento(
                validated_data["documento"], ignore_id=instance.id
            )
        if "telefone" in validated_data:
            ColaboradorValidationService.validate_telefone(
                validated_data["telefone"], ignore_id=instance.id
            )
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()
        return instance

    @staticmethod
    def promover_voluntario(instance: Colaborador, cargo: str) -> Colaborador:
        if instance.tipo_colaborador != TipoColaborador.VOLUNTARIO:
            raise ValidationError(
                {"detail": "Apenas voluntários podem ser promovidos por este endpoint."}
            )
        instance.tipo_colaborador = TipoColaborador.FUNCIONARIO
        instance.cargo = cargo
        instance.save()
        return instance

    @staticmethod
    def registrar_saida(instance: Colaborador, data_saida) -> Colaborador:
        instance.trabalhando_atualmente = False
        instance.data_saida = data_saida
        instance.save()
        return instance

    @staticmethod
    def soft_delete(instance: Colaborador) -> None:
        instance.ativo = False
        instance.save()
