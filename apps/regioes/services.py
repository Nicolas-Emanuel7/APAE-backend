from .models import Regiao


class RegiaoService:

    @staticmethod
    def create(validated_data: dict) -> Regiao:
        validated_data['ativo'] = True
        return Regiao.objects.create(**validated_data)

    @staticmethod
    def soft_delete(regiao: Regiao) -> None:
        regiao.ativo = False
        regiao.save()
