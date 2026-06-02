import pytest

from apps.galeria.models import (
    GaleriaImagem,
    GaleriaItem,
    TipoEventoChoices,
)


@pytest.mark.django_db
def test_galeria_item_defaults_e_str():
    item = GaleriaItem.objects.create(
        titulo="Festa Junina",
        data_evento="2024-06-20",
        tipo_evento=TipoEventoChoices.COMEMORACAO,
    )

    assert item.ativo is True
    assert item.destaque is False
    assert item.visivel_publicamente is True
    assert str(item) == "Festa Junina"


@pytest.mark.django_db
def test_galeria_item_ordering_por_data_desc():
    GaleriaItem.objects.create(
        titulo="Antigo",
        data_evento="2023-01-01",
        tipo_evento=TipoEventoChoices.EVENTO,
    )
    GaleriaItem.objects.create(
        titulo="Recente",
        data_evento="2024-01-01",
        tipo_evento=TipoEventoChoices.EVENTO,
    )

    titulos = list(GaleriaItem.objects.values_list("titulo", flat=True))

    assert titulos == ["Recente", "Antigo"]


@pytest.mark.django_db
def test_galeria_imagem_relacionamento_e_ordering():
    item = GaleriaItem.objects.create(
        titulo="Oficina",
        data_evento="2024-03-10",
        tipo_evento=TipoEventoChoices.OFICINA,
    )
    GaleriaImagem.objects.create(
        galeria_item=item, imagem="galeria/imagens/b.png", ordem_exibicao=2
    )
    GaleriaImagem.objects.create(
        galeria_item=item, imagem="galeria/imagens/a.png", ordem_exibicao=1
    )

    ordens = list(item.imagens.values_list("ordem_exibicao", flat=True))

    assert ordens == [1, 2]
    assert item.imagens.count() == 2


@pytest.mark.django_db
def test_galeria_imagem_soft_delete():
    item = GaleriaItem.objects.create(
        titulo="Projeto",
        data_evento="2024-04-01",
        tipo_evento=TipoEventoChoices.PROJETO,
    )
    imagem = GaleriaImagem.objects.create(
        galeria_item=item, imagem="galeria/imagens/x.png"
    )

    imagem.ativo = False
    imagem.save()
    imagem.refresh_from_db()

    assert imagem.ativo is False
