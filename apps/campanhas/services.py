from .models import Campanha


class CampanhaService:

    @staticmethod
    def create(validated_data: dict) -> Campanha:
        validated_data["ativo"] = True
        return Campanha.objects.create(**validated_data)

    @staticmethod
    def soft_delete(campanha: Campanha) -> None:
        campanha.ativo = False
        campanha.save()
