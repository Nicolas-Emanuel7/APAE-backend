# pylint: disable=redefined-outer-name
import io

import pytest
from django.core.files.uploadedfile import SimpleUploadedFile
from PIL import Image

from apps.galeria.models import (
    GaleriaImagem,
    GaleriaItem,
    TipoEventoChoices,
)
from apps.galeria.services import GaleriaImagemService, GaleriaItemService


def _imagem_png(nome="img.png"):
    buffer = io.BytesIO()
    Image.new("RGB", (1, 1)).save(buffer, format="PNG")
    buffer.seek(0)
    return SimpleUploadedFile(nome, buffer.read(), content_type="image/png")


@pytest.fixture
def item(db):
    return GaleriaItem.objects.create(
        titulo="Evento",
        data_evento="2024-05-10",
        tipo_evento=TipoEventoChoices.EVENTO,
    )


@pytest.mark.django_db
def test_item_create_forca_ativo():
    item = GaleriaItemService.create(
        {
            "titulo": "Campanha",
            "data_evento": "2024-02-01",
            "tipo_evento": TipoEventoChoices.CAMPANHA,
        }
    )

    assert item.ativo is True


@pytest.mark.django_db
def test_definir_capa_substitui(item):
    GaleriaItemService.definir_capa(item, _imagem_png("capa.png"))
    item.refresh_from_db()

    assert bool(item.capa) is True
    assert "galeria/capas/" in item.capa.url


@pytest.mark.django_db
def test_item_soft_delete(item):
    GaleriaItemService.soft_delete(item)
    item.refresh_from_db()

    assert item.ativo is False


@pytest.mark.django_db
def test_adicionar_imagens_ordem_sequencial(item):
    criadas = GaleriaImagemService.adicionar_imagens(
        item, [_imagem_png("a.png"), _imagem_png("b.png"), _imagem_png("c.png")]
    )

    assert len(criadas) == 3
    ordens = list(item.imagens.values_list("ordem_exibicao", flat=True))
    assert ordens == [1, 2, 3]


@pytest.mark.django_db
def test_adicionar_imagens_continua_apos_existentes(item):
    GaleriaImagem.objects.create(
        galeria_item=item, imagem="galeria/imagens/old.png", ordem_exibicao=5
    )

    GaleriaImagemService.adicionar_imagens(item, [_imagem_png("nova.png")])

    nova = item.imagens.order_by("-ordem_exibicao").first()
    assert nova.ordem_exibicao == 6


@pytest.mark.django_db
def test_reordenar_atualiza_ordens(item):
    img_a = GaleriaImagem.objects.create(
        galeria_item=item, imagem="galeria/imagens/a.png", ordem_exibicao=1
    )
    img_b = GaleriaImagem.objects.create(
        galeria_item=item, imagem="galeria/imagens/b.png", ordem_exibicao=2
    )

    GaleriaImagemService.reordenar(
        item,
        [
            {"id": img_a.id, "ordem_exibicao": 10},
            {"id": img_b.id, "ordem_exibicao": 1},
        ],
    )

    img_a.refresh_from_db()
    img_b.refresh_from_db()
    assert img_a.ordem_exibicao == 10
    assert img_b.ordem_exibicao == 1


@pytest.mark.django_db
def test_reordenar_ignora_imagem_de_outro_item(item):
    outro = GaleriaItem.objects.create(
        titulo="Outro",
        data_evento="2024-01-01",
        tipo_evento=TipoEventoChoices.OUTRO,
    )
    img_externa = GaleriaImagem.objects.create(
        galeria_item=outro, imagem="galeria/imagens/x.png", ordem_exibicao=1
    )

    GaleriaImagemService.reordenar(item, [{"id": img_externa.id, "ordem_exibicao": 99}])

    img_externa.refresh_from_db()
    assert img_externa.ordem_exibicao == 1


@pytest.mark.django_db
def test_imagem_soft_delete(item):
    imagem = GaleriaImagem.objects.create(
        galeria_item=item, imagem="galeria/imagens/x.png"
    )

    GaleriaImagemService.soft_delete(imagem)
    imagem.refresh_from_db()

    assert imagem.ativo is False
