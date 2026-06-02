# pylint: disable=redefined-outer-name
import io

import pytest
from django.contrib.auth import get_user_model
from django.core.files.uploadedfile import SimpleUploadedFile
from PIL import Image
from rest_framework.test import APIClient

from apps.galeria.models import (
    GaleriaImagem,
    GaleriaItem,
    TipoEventoChoices,
)

User = get_user_model()


def _imagem_png(nome="img.png"):
    buffer = io.BytesIO()
    Image.new("RGB", (1, 1)).save(buffer, format="PNG")
    buffer.seek(0)
    return SimpleUploadedFile(nome, buffer.read(), content_type="image/png")


@pytest.fixture
def client():
    return APIClient()


@pytest.fixture
def staff_user(db):
    return User.objects.create_user(
        username="staff",
        email="staff@example.com",
        password="senha12345",
        is_staff=True,
    )


@pytest.fixture
def comum_user(db):
    return User.objects.create_user(
        username="comum",
        email="comum@example.com",
        password="senha12345",
    )


def _item(**kwargs):
    defaults = {
        "titulo": "Evento",
        "data_evento": "2024-05-10",
        "tipo_evento": TipoEventoChoices.EVENTO,
    }
    defaults.update(kwargs)
    return GaleriaItem.objects.create(**defaults)


@pytest.mark.django_db
def test_public_lista_apenas_ativos_e_visiveis(client):
    _item(titulo="Visivel")
    _item(titulo="Oculto", visivel_publicamente=False)
    _item(titulo="Inativo", ativo=False)

    resp = client.get("/api/v1/galeria/")

    assert resp.status_code == 200
    titulos = [m["titulo"] for m in resp.json()["results"]]
    assert titulos == ["Visivel"]


@pytest.mark.django_db
def test_public_paginacao(client):
    for i in range(15):
        _item(titulo=f"Item {i:02d}", data_evento=f"2024-01-{i + 1:02d}")

    resp = client.get("/api/v1/galeria/", {"page_size": 5})

    body = resp.json()
    assert body["count"] == 15
    assert len(body["results"]) == 5
    assert body["next"] is not None


@pytest.mark.django_db
def test_public_filtra_por_tipo(client):
    _item(titulo="Oficina", tipo_evento=TipoEventoChoices.OFICINA)
    _item(titulo="Campanha", tipo_evento=TipoEventoChoices.CAMPANHA)

    resp = client.get("/api/v1/galeria/", {"tipo_evento": TipoEventoChoices.OFICINA})

    titulos = [m["titulo"] for m in resp.json()["results"]]
    assert titulos == ["Oficina"]


@pytest.mark.django_db
def test_public_nao_retorna_imagens_inativas(client):
    item = _item(titulo="Com imagens")
    GaleriaImagem.objects.create(
        galeria_item=item, imagem="galeria/imagens/a.png", ordem_exibicao=1
    )
    GaleriaImagem.objects.create(
        galeria_item=item,
        imagem="galeria/imagens/b.png",
        ordem_exibicao=2,
        ativo=False,
    )

    resp = client.get(f"/api/v1/galeria/{item.id}/")

    assert len(resp.json()["imagens"]) == 1


@pytest.mark.django_db
def test_admin_sem_jwt_nao_acessa(client):
    resp = client.get("/api/v1/admin/galeria/")

    assert resp.status_code == 401


@pytest.mark.django_db
def test_admin_sem_is_staff_403(client, comum_user):
    client.force_authenticate(user=comum_user)

    resp = client.get("/api/v1/admin/galeria/")

    assert resp.status_code == 403


@pytest.mark.django_db
def test_admin_cria_item_retorna_id_e_timestamps(client, staff_user):
    client.force_authenticate(user=staff_user)

    resp = client.post(
        "/api/v1/admin/galeria/",
        {
            "titulo": "Nova",
            "data_evento": "2024-06-01",
            "tipo_evento": TipoEventoChoices.PROJETO,
        },
        format="json",
    )

    assert resp.status_code == 201
    body = resp.json()
    assert "id" in body
    assert "criado_em" in body
    assert body["ativo"] is True


@pytest.mark.django_db
def test_admin_destroy_faz_soft_delete(client, staff_user):
    client.force_authenticate(user=staff_user)
    item = _item()

    resp = client.delete(f"/api/v1/admin/galeria/{item.id}/")

    assert resp.status_code == 204
    item.refresh_from_db()
    assert item.ativo is False


@pytest.mark.django_db
def test_admin_upload_capa_substitui(client, staff_user):
    client.force_authenticate(user=staff_user)
    item = _item()

    resp = client.patch(
        f"/api/v1/admin/galeria/{item.id}/upload-capa/",
        {"capa": _imagem_png("capa.png")},
        format="multipart",
    )

    assert resp.status_code == 200
    item.refresh_from_db()
    assert bool(item.capa) is True


@pytest.mark.django_db
def test_admin_upload_imagens_multiplo(client, staff_user):
    client.force_authenticate(user=staff_user)
    item = _item()

    resp = client.post(
        f"/api/v1/admin/galeria/{item.id}/upload-imagens/",
        {"imagens": [_imagem_png("a.png"), _imagem_png("b.png")]},
        format="multipart",
    )

    assert resp.status_code == 201
    assert item.imagens.count() == 2
    ordens = list(item.imagens.values_list("ordem_exibicao", flat=True))
    assert ordens == [1, 2]


@pytest.mark.django_db
def test_admin_reordenar_imagens(client, staff_user):
    client.force_authenticate(user=staff_user)
    item = _item()
    img_a = GaleriaImagem.objects.create(
        galeria_item=item, imagem="galeria/imagens/a.png", ordem_exibicao=1
    )
    img_b = GaleriaImagem.objects.create(
        galeria_item=item, imagem="galeria/imagens/b.png", ordem_exibicao=2
    )

    resp = client.patch(
        f"/api/v1/admin/galeria/{item.id}/reordenar-imagens/",
        {
            "ordens": [
                {"id": img_a.id, "ordem_exibicao": 9},
                {"id": img_b.id, "ordem_exibicao": 1},
            ]
        },
        format="json",
    )

    assert resp.status_code == 200
    img_a.refresh_from_db()
    assert img_a.ordem_exibicao == 9


@pytest.mark.django_db
def test_admin_imagem_update_legenda(client, staff_user):
    client.force_authenticate(user=staff_user)
    item = _item()
    imagem = GaleriaImagem.objects.create(
        galeria_item=item, imagem="galeria/imagens/a.png", ordem_exibicao=1
    )

    resp = client.patch(
        f"/api/v1/admin/galeria-imagens/{imagem.id}/",
        {"legenda": "Nova legenda"},
        format="json",
    )

    assert resp.status_code == 200
    imagem.refresh_from_db()
    assert imagem.legenda == "Nova legenda"


@pytest.mark.django_db
def test_admin_imagem_destroy_soft_delete(client, staff_user):
    client.force_authenticate(user=staff_user)
    item = _item()
    imagem = GaleriaImagem.objects.create(
        galeria_item=item, imagem="galeria/imagens/a.png", ordem_exibicao=1
    )

    resp = client.delete(f"/api/v1/admin/galeria-imagens/{imagem.id}/")

    assert resp.status_code == 204
    imagem.refresh_from_db()
    assert imagem.ativo is False
