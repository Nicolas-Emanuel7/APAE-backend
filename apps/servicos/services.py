from .models import Servico


class ServicoService:

    @staticmethod
    def create(validated_data: dict) -> Servico:
        validated_data["ativo"] = True
        return Servico.objects.create(**validated_data)

    @staticmethod
    def soft_delete(servico: Servico) -> None:
        servico.ativo = False
        servico.save()
