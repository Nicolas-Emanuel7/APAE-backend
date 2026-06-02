import pytest

from apps.transparencia_documental.models import (
    TipoDocumentoChoices,
    TransparenciaCategoria,
    TransparenciaDocumento,
)
from apps.transparencia_documental.serializers import (
    AdminCreateDocumentoSerializer,
    DocumentoAdminSerializer,
    DocumentoPublicSerializer,
)


@pytest.mark.django_db
def test_create_documento_link_sem_url_invalido():
    categoria = TransparenciaCategoria.objects.create(nome="Editais")
    serializer = AdminCreateDocumentoSerializer(
        data={
            "titulo": "Edital",
            "categoria": categoria.id,
            "tipo_documento": TipoDocumentoChoices.LINK,
        }
    )

    assert serializer.is_valid() is False
    assert "url_link" in serializer.errors


@pytest.mark.django_db
def test_create_documento_pdf_sem_arquivo_invalido():
    categoria = TransparenciaCategoria.objects.create(nome="Editais")
    serializer = AdminCreateDocumentoSerializer(
        data={
            "titulo": "Edital",
            "categoria": categoria.id,
            "tipo_documento": TipoDocumentoChoices.PDF,
        }
    )

    assert serializer.is_valid() is False
    assert "arquivo" in serializer.errors


@pytest.mark.django_db
def test_create_documento_link_valido():
    categoria = TransparenciaCategoria.objects.create(nome="Editais")
    serializer = AdminCreateDocumentoSerializer(
        data={
            "titulo": "Edital",
            "categoria": categoria.id,
            "tipo_documento": TipoDocumentoChoices.LINK,
            "url_link": "https://example.com/edital",
        }
    )

    assert serializer.is_valid(), serializer.errors


@pytest.mark.django_db
def test_public_serializer_nao_expoe_arquivo_nem_ativo():
    categoria = TransparenciaCategoria.objects.create(nome="Editais")
    documento = TransparenciaDocumento.objects.create(
        titulo="Edital",
        categoria=categoria,
        tipo_documento=TipoDocumentoChoices.LINK,
        url_link="https://example.com/edital",
    )

    data = DocumentoPublicSerializer(documento).data

    assert "arquivo" not in data
    assert "url_link" not in data
    assert "ativo" not in data


@pytest.mark.django_db
def test_admin_serializer_expoe_ativo_e_timestamps():
    categoria = TransparenciaCategoria.objects.create(nome="Editais")
    documento = TransparenciaDocumento.objects.create(
        titulo="Edital",
        categoria=categoria,
        tipo_documento=TipoDocumentoChoices.LINK,
        url_link="https://example.com/edital",
    )

    data = DocumentoAdminSerializer(documento).data

    assert data["ativo"] is True
    assert "criado_em" in data
    assert "atualizado_em" in data
