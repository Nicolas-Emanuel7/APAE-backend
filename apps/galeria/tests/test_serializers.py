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
from apps.galeria.serializers import (
    AdminCreateGaleriaItemSerializer,
    AdminUpdateGaleriaImagemSerializer,
    AdminUpdateGaleriaItemSerializer,
    GaleriaItemAdminSerializer,
    GaleriaItemPublicSerializer,
    UploadGaleriaImagemSerializer,
)

AUTO_FIELDS = ("id", "ativo", "criado_em", "atualizado_em")


def _imagem_png(nome="img.png"):
    buffer = io.BytesIO()
    Image.new("RGB", (1, 1)).save(buffer, format="PNG")
    buffer.seek(0)
    return SimpleUploadedFile(nome, buffer.read(), content_type="image/png")


def test_create_e_update_item_nao_expoem_auto_fields():
    for serializer_cls in (
        AdminCreateGaleriaItemSerializer,
        AdminUpdateGaleriaItemSerializer,
    ):
        campos = set(serializer_cls().fields.keys())
        for proibido in AUTO_FIELDS:
            assert proibido not in campos


def test_update_imagem_nao_expoe_auto_fields():
    campos = set(AdminUpdateGaleriaImagemSerializer().fields.keys())

    for proibido in AUTO_FIELDS:
        assert proibido not in campos


def test_upload_imagens_aceita_lista():
    serializer = UploadGaleriaImagemSerializer(
        data={"imagens": [_imagem_png("a.png"), _imagem_png("b.png")]}
    )

    assert serializer.is_valid(), serializer.errors
    assert len(serializer.validated_data["imagens"]) == 2


def test_upload_imagens_rejeita_lista_vazia():
    serializer = UploadGaleriaImagemSerializer(data={"imagens": []})

    assert not serializer.is_valid()


@pytest.mark.django_db
def test_admin_serializer_expoe_ativo_timestamps_e_imagens():
    item = GaleriaItem.objects.create(
        titulo="Evento",
        data_evento="2024-05-10",
        tipo_evento=TipoEventoChoices.EVENTO,
    )
    GaleriaImagem.objects.create(
        galeria_item=item, imagem="galeria/imagens/a.png", ordem_exibicao=1
    )

    data = GaleriaItemAdminSerializer(item).data

    assert data["ativo"] is True
    assert "criado_em" in data
    assert "atualizado_em" in data
    assert len(data["imagens"]) == 1


@pytest.mark.django_db
def test_public_serializer_oculta_campos_internos_e_imagens_inativas():
    item = GaleriaItem.objects.create(
        titulo="Evento",
        data_evento="2024-05-10",
        tipo_evento=TipoEventoChoices.EVENTO,
    )
    GaleriaImagem.objects.create(
        galeria_item=item, imagem="galeria/imagens/visivel.png", ordem_exibicao=1
    )
    GaleriaImagem.objects.create(
        galeria_item=item,
        imagem="galeria/imagens/oculta.png",
        ordem_exibicao=2,
        ativo=False,
    )

    data = GaleriaItemPublicSerializer(item).data

    assert "ativo" not in data
    assert "visivel_publicamente" not in data
    assert len(data["imagens"]) == 1
