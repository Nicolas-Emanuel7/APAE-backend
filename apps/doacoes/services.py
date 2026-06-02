from .models import ConfiguracaoPix, MeioDoacao, NecessidadeDoacao


class ConfiguracaoPixService:

    @staticmethod
    def _desativar_outras(instance: ConfiguracaoPix) -> None:
        ConfiguracaoPix.objects.exclude(pk=instance.pk).update(ativo=False)

    @staticmethod
    def create(validated_data: dict) -> ConfiguracaoPix:
        validated_data["ativo"] = True
        configuracao = ConfiguracaoPix.objects.create(**validated_data)
        ConfiguracaoPixService._desativar_outras(configuracao)
        return configuracao

    @staticmethod
    def update(instance: ConfiguracaoPix, validated_data: dict) -> ConfiguracaoPix:
        for campo, valor in validated_data.items():
            setattr(instance, campo, valor)
        instance.save()
        if instance.ativo:
            ConfiguracaoPixService._desativar_outras(instance)
        return instance

    @staticmethod
    def definir_qr_code(instance: ConfiguracaoPix, arquivo) -> ConfiguracaoPix:
        instance.qr_code_imagem = arquivo
        instance.save()
        return instance

    @staticmethod
    def soft_delete(instance: ConfiguracaoPix) -> None:
        instance.ativo = False
        instance.save()


class MeioDoacaoService:

    @staticmethod
    def create(validated_data: dict) -> MeioDoacao:
        validated_data["ativo"] = True
        return MeioDoacao.objects.create(**validated_data)

    @staticmethod
    def soft_delete(instance: MeioDoacao) -> None:
        instance.ativo = False
        instance.save()


class NecessidadeDoacaoService:

    @staticmethod
    def create(validated_data: dict) -> NecessidadeDoacao:
        validated_data["ativo"] = True
        return NecessidadeDoacao.objects.create(**validated_data)

    @staticmethod
    def soft_delete(instance: NecessidadeDoacao) -> None:
        instance.ativo = False
        instance.save()
