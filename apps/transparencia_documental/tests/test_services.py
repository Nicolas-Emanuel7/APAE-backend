import pytest
from django.core.files.uploadedfile import SimpleUploadedFile
from django.http import Http404
from rest_framework import serializers

from apps.transparencia_documental.models import (
    TipoDocumentoChoices,
    TransparenciaCategoria,
    TransparenciaDocumento,
)
from apps.transparencia_documental.services import (
    TransparenciaCategoriaService,
    TransparenciaDocumentoService,
)


@pytest.mark.django_db
def test_categoria_create_define_ativo_true():
    categoria = TransparenciaCategoriaService.create(
        {"nome": "Prestacao de Contas", "ordem_exibicao": 1}
    )

    assert categoria.ativo is True


@pytest.mark.django_db
def test_categoria_soft_delete():
    categoria = TransparenciaCategoria.objects.create(nome="Editais")

    TransparenciaCategoriaService.soft_delete(categoria)
    categoria.refresh_from_db()

    assert categoria.ativo is False


def test_validar_tipo_link_sem_url_lanca_erro():
    with pytest.raises(serializers.ValidationError):
        TransparenciaDocumentoService.validar_tipo_documento(
            TipoDocumentoChoices.LINK, None, None
        )


def test_validar_tipo_pdf_sem_arquivo_lanca_erro():
    with pytest.raises(serializers.ValidationError):
        TransparenciaDocumentoService.validar_tipo_documento(
            TipoDocumentoChoices.PDF, None, "https://example.com"
        )


def test_validar_tipo_link_valido_nao_lanca():
    TransparenciaDocumentoService.validar_tipo_documento(
        TipoDocumentoChoices.LINK, None, "https://example.com"
    )


@pytest.mark.django_db
def test_documento_create_define_ativo_true():
    categoria = TransparenciaCategoria.objects.create(nome="Relatorios")
    documento = TransparenciaDocumentoService.create(
        {
            "titulo": "Relatorio Anual",
            "categoria": categoria,
            "tipo_documento": TipoDocumentoChoices.LINK,
            "url_link": "https://example.com/rel",
        }
    )

    assert documento.ativo is True


@pytest.mark.django_db
def test_documento_soft_delete():
    categoria = TransparenciaCategoria.objects.create(nome="Contratos")
    documento = TransparenciaDocumento.objects.create(
        titulo="Contrato",
        categoria=categoria,
        tipo_documento=TipoDocumentoChoices.LINK,
        url_link="https://example.com/c",
    )

    TransparenciaDocumentoService.soft_delete(documento)
    documento.refresh_from_db()

    assert documento.ativo is False


@pytest.mark.django_db
def test_resolver_download_link_retorna_url():
    categoria = TransparenciaCategoria.objects.create(nome="Links")
    documento = TransparenciaDocumento.objects.create(
        titulo="Portal",
        categoria=categoria,
        tipo_documento=TipoDocumentoChoices.LINK,
        url_link="https://example.com/portal",
    )

    assert (
        TransparenciaDocumentoService.resolver_download(documento)
        == "https://example.com/portal"
    )


@pytest.mark.django_db
def test_resolver_download_arquivo_retorna_url_storage():
    categoria = TransparenciaCategoria.objects.create(nome="Arquivos")
    documento = TransparenciaDocumento.objects.create(
        titulo="PDF",
        categoria=categoria,
        tipo_documento=TipoDocumentoChoices.PDF,
        arquivo=SimpleUploadedFile(
            "doc.pdf", b"conteudo", content_type="application/pdf"
        ),
    )

    url = TransparenciaDocumentoService.resolver_download(documento)

    assert "transparencia/" in url
    assert url == documento.arquivo.url


@pytest.mark.django_db
def test_resolver_download_link_sem_url_lanca_404():
    categoria = TransparenciaCategoria.objects.create(nome="Quebrado")
    documento = TransparenciaDocumento.objects.create(
        titulo="Sem link",
        categoria=categoria,
        tipo_documento=TipoDocumentoChoices.LINK,
    )

    with pytest.raises(Http404):
        TransparenciaDocumentoService.resolver_download(documento)
