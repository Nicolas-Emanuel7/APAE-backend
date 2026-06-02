import pytest
from django.db.models import ProtectedError

from apps.transparencia_documental.models import (
    TipoDocumentoChoices,
    TransparenciaCategoria,
    TransparenciaDocumento,
)


@pytest.mark.django_db
def test_categoria_default_ativo_true():
    categoria = TransparenciaCategoria.objects.create(nome="Prestacao de Contas")

    assert categoria.pk is not None
    assert categoria.ativo is True
    assert str(categoria) == "Prestacao de Contas"


@pytest.mark.django_db
def test_documento_default_ativo_true_e_str():
    categoria = TransparenciaCategoria.objects.create(nome="Editais")
    documento = TransparenciaDocumento.objects.create(
        titulo="Edital 01",
        categoria=categoria,
        tipo_documento=TipoDocumentoChoices.LINK,
        url_link="https://example.com/edital.pdf",
    )

    assert documento.ativo is True
    assert documento.visivel_publicamente is True
    assert str(documento) == "Edital 01"


@pytest.mark.django_db
def test_categoria_ordering_por_ordem_exibicao():
    TransparenciaCategoria.objects.create(nome="B", ordem_exibicao=2)
    TransparenciaCategoria.objects.create(nome="A", ordem_exibicao=1)

    nomes = list(TransparenciaCategoria.objects.values_list("nome", flat=True))

    assert nomes == ["A", "B"]


@pytest.mark.django_db
def test_documento_ordering_por_data_referencia_desc():
    categoria = TransparenciaCategoria.objects.create(nome="Relatorios")
    TransparenciaDocumento.objects.create(
        titulo="Antigo",
        categoria=categoria,
        tipo_documento=TipoDocumentoChoices.LINK,
        url_link="https://example.com/a",
        data_referencia="2020-01-01",
    )
    TransparenciaDocumento.objects.create(
        titulo="Recente",
        categoria=categoria,
        tipo_documento=TipoDocumentoChoices.LINK,
        url_link="https://example.com/b",
        data_referencia="2024-01-01",
    )

    titulos = list(TransparenciaDocumento.objects.values_list("titulo", flat=True))

    assert titulos == ["Recente", "Antigo"]


@pytest.mark.django_db
def test_documento_relacao_categoria_related_name():
    categoria = TransparenciaCategoria.objects.create(nome="Contratos")
    documento = TransparenciaDocumento.objects.create(
        titulo="Contrato 1",
        categoria=categoria,
        tipo_documento=TipoDocumentoChoices.LINK,
        url_link="https://example.com/c",
    )

    assert list(categoria.documentos.all()) == [documento]


@pytest.mark.django_db
def test_categoria_protect_impede_delete_com_documentos():
    categoria = TransparenciaCategoria.objects.create(nome="Balancos")
    TransparenciaDocumento.objects.create(
        titulo="Balanco 2024",
        categoria=categoria,
        tipo_documento=TipoDocumentoChoices.LINK,
        url_link="https://example.com/d",
    )

    with pytest.raises(ProtectedError):
        categoria.delete()
