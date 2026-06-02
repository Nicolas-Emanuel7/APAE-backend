# pylint: disable=redefined-outer-name
import io

import pytest
from django.contrib.auth import get_user_model
from django.core.files.uploadedfile import SimpleUploadedFile
from PIL import Image
from rest_framework.test import APIClient

from apps.doacoes.models import (
    ConfiguracaoPix,
    MeioDoacao,
    NecessidadeDoacao,
    PrioridadeChoices,
    TipoChaveChoices,
    TipoMeioDoacaoChoices,
)

User = get_user_model()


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


def _imagem_png():
    buffer = io.BytesIO()
    Image.new("RGB", (1, 1)).save(buffer, format="PNG")
    buffer.seek(0)
    return SimpleUploadedFile("qr.png", buffer.read(), content_type="image/png")


def _pix(**kwargs):
    defaults = {
        "nome_recebedor": "APAE",
        "banco": "Banco X",
        "chave_pix": "apae@example.com",
        "tipo_chave": TipoChaveChoices.EMAIL,
        "codigo_pix_copia_cola": "00020126...",
    }
    defaults.update(kwargs)
    return ConfiguracaoPix.objects.create(**defaults)


@pytest.mark.django_db
def test_public_pix_lista_apenas_ativos(client):
    _pix(nome_recebedor="Ativa")
    _pix(nome_recebedor="Inativa", ativo=False)

    resp = client.get("/api/v1/doacoes/pix/")

    assert resp.status_code == 200
    nomes = [p["nome_recebedor"] for p in resp.json()]
    assert nomes == ["Ativa"]


@pytest.mark.django_db
def test_public_meios_lista_apenas_ativos_ordenados(client):
    MeioDoacao.objects.create(
        nome="Segundo",
        tipo=TipoMeioDoacaoChoices.OUTRO,
        descricao="d",
        ordem_exibicao=2,
    )
    MeioDoacao.objects.create(
        nome="Primeiro",
        tipo=TipoMeioDoacaoChoices.OUTRO,
        descricao="d",
        ordem_exibicao=1,
    )
    MeioDoacao.objects.create(
        nome="Inativo",
        tipo=TipoMeioDoacaoChoices.OUTRO,
        descricao="d",
        ativo=False,
    )

    resp = client.get("/api/v1/doacoes/meios/")

    nomes = [m["nome"] for m in resp.json()]
    assert nomes == ["Primeiro", "Segundo"]


@pytest.mark.django_db
def test_public_necessidades_lista_apenas_ativas(client):
    NecessidadeDoacao.objects.create(
        titulo="Visivel", descricao="d", prioridade=PrioridadeChoices.ALTA
    )
    NecessidadeDoacao.objects.create(
        titulo="Inativa",
        descricao="d",
        prioridade=PrioridadeChoices.BAIXA,
        ativo=False,
    )

    resp = client.get("/api/v1/doacoes/necessidades/")

    titulos = [n["titulo"] for n in resp.json()]
    assert titulos == ["Visivel"]


@pytest.mark.django_db
def test_admin_sem_jwt_nao_acessa(client):
    resp = client.get("/api/v1/admin/doacoes/pix/")

    assert resp.status_code == 401


@pytest.mark.django_db
def test_admin_sem_is_staff_403(client, comum_user):
    client.force_authenticate(user=comum_user)

    resp = client.get("/api/v1/admin/doacoes/pix/")

    assert resp.status_code == 403


@pytest.mark.django_db
def test_admin_cria_pix_retorna_id_e_timestamps(client, staff_user):
    client.force_authenticate(user=staff_user)

    resp = client.post(
        "/api/v1/admin/doacoes/pix/",
        {
            "nome_recebedor": "APAE",
            "banco": "Banco X",
            "chave_pix": "apae@example.com",
            "tipo_chave": TipoChaveChoices.EMAIL,
            "codigo_pix_copia_cola": "00020126...",
        },
        format="json",
    )

    assert resp.status_code == 201
    body = resp.json()
    assert "id" in body
    assert "criado_em" in body
    assert body["ativo"] is True


@pytest.mark.django_db
def test_admin_cria_segundo_pix_desativa_anterior(client, staff_user):
    client.force_authenticate(user=staff_user)
    primeira = _pix(nome_recebedor="Antiga")

    resp = client.post(
        "/api/v1/admin/doacoes/pix/",
        {
            "nome_recebedor": "Nova",
            "banco": "Banco Y",
            "chave_pix": "nova@example.com",
            "tipo_chave": TipoChaveChoices.EMAIL,
            "codigo_pix_copia_cola": "00020126...",
        },
        format="json",
    )

    assert resp.status_code == 201
    primeira.refresh_from_db()
    assert primeira.ativo is False
    assert ConfiguracaoPix.objects.filter(ativo=True).count() == 1


@pytest.mark.django_db
def test_admin_upload_qr_code_substitui(client, staff_user):
    client.force_authenticate(user=staff_user)
    pix = _pix()

    resp = client.patch(
        f"/api/v1/admin/doacoes/pix/{pix.id}/upload-qr-code/",
        {"qr_code_imagem": _imagem_png()},
        format="multipart",
    )

    assert resp.status_code == 200
    pix.refresh_from_db()
    assert bool(pix.qr_code_imagem) is True


@pytest.mark.django_db
def test_admin_destroy_pix_faz_soft_delete(client, staff_user):
    client.force_authenticate(user=staff_user)
    pix = _pix()

    resp = client.delete(f"/api/v1/admin/doacoes/pix/{pix.id}/")

    assert resp.status_code == 204
    pix.refresh_from_db()
    assert pix.ativo is False


@pytest.mark.django_db
def test_admin_cria_meio_retorna_id(client, staff_user):
    client.force_authenticate(user=staff_user)

    resp = client.post(
        "/api/v1/admin/doacoes/meios/",
        {
            "nome": "Conta",
            "tipo": TipoMeioDoacaoChoices.CONTA_BANCARIA,
            "descricao": "Detalhes da conta",
        },
        format="json",
    )

    assert resp.status_code == 201
    assert "id" in resp.json()


@pytest.mark.django_db
def test_admin_cria_necessidade_retorna_id(client, staff_user):
    client.force_authenticate(user=staff_user)

    resp = client.post(
        "/api/v1/admin/doacoes/necessidades/",
        {
            "titulo": "Fraldas",
            "descricao": "Precisamos de fraldas",
            "prioridade": PrioridadeChoices.URGENTE,
        },
        format="json",
    )

    assert resp.status_code == 201
    assert "id" in resp.json()
