from django.utils import timezone

from .models import Noticia


class NoticiaService:

    @staticmethod
    def create(validated_data: dict) -> Noticia:
        validated_data['ativo'] = True
        if validated_data.get('publicada') and not validated_data.get('publicado_em'):
            validated_data['publicado_em'] = timezone.now()
        return Noticia.objects.create(**validated_data)

    @staticmethod
    def update(instance: Noticia, validated_data: dict) -> Noticia:
        if validated_data.get('publicada') and not instance.publicado_em:
            validated_data['publicado_em'] = timezone.now()
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()
        return instance

    @staticmethod
    def soft_delete(noticia: Noticia) -> None:
        noticia.ativo = False
        noticia.save()
