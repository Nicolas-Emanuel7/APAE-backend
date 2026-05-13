from .models import InformacaoInstitucional


class InformacaoInstitucionalService:

    @staticmethod
    def create(validated_data: dict) -> InformacaoInstitucional:
        validated_data['ativo'] = True
        return InformacaoInstitucional.objects.create(**validated_data)

    @staticmethod
    def soft_delete(informacao: InformacaoInstitucional) -> None:
        informacao.ativo = False
        informacao.save()
