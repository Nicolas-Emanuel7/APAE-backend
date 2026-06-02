from django.http import Http404
from rest_framework import serializers

from .models import (
    TipoDocumentoChoices,
    TransparenciaCategoria,
    TransparenciaDocumento,
)


class TransparenciaCategoriaService:

    @staticmethod
    def create(validated_data: dict) -> TransparenciaCategoria:
        validated_data["ativo"] = True
        return TransparenciaCategoria.objects.create(**validated_data)

    @staticmethod
    def soft_delete(categoria: TransparenciaCategoria) -> None:
        categoria.ativo = False
        categoria.save()


class TransparenciaDocumentoService:

    @staticmethod
    def validar_tipo_documento(tipo, arquivo, url_link) -> None:
        if tipo in (TipoDocumentoChoices.PDF, TipoDocumentoChoices.ARQUIVO):
            if not arquivo:
                raise serializers.ValidationError(
                    {"arquivo": "Obrigatorio para documentos do tipo PDF ou ARQUIVO."}
                )
        elif tipo == TipoDocumentoChoices.LINK:
            if not url_link:
                raise serializers.ValidationError(
                    {"url_link": "Obrigatorio para documentos do tipo LINK."}
                )

    @staticmethod
    def create(validated_data: dict) -> TransparenciaDocumento:
        TransparenciaDocumentoService.validar_tipo_documento(
            validated_data.get("tipo_documento"),
            validated_data.get("arquivo"),
            validated_data.get("url_link"),
        )
        validated_data["ativo"] = True
        return TransparenciaDocumento.objects.create(**validated_data)

    @staticmethod
    def update(
        documento: TransparenciaDocumento, validated_data: dict
    ) -> TransparenciaDocumento:
        for campo, valor in validated_data.items():
            setattr(documento, campo, valor)
        TransparenciaDocumentoService.validar_tipo_documento(
            documento.tipo_documento,
            documento.arquivo,
            documento.url_link,
        )
        documento.save()
        return documento

    @staticmethod
    def soft_delete(documento: TransparenciaDocumento) -> None:
        documento.ativo = False
        documento.save()

    @staticmethod
    def resolver_download(documento: TransparenciaDocumento) -> str:
        if documento.tipo_documento == TipoDocumentoChoices.LINK:
            if not documento.url_link:
                raise Http404("Link externo nao disponivel.")
            return documento.url_link
        if not documento.arquivo:
            raise Http404("Arquivo nao disponivel.")
        return documento.arquivo.url
