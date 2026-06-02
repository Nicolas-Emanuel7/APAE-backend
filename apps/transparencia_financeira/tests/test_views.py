# pylint: disable=redefined-outer-name
import pytest
from django.contrib.auth import get_user_model
from django.core.files.uploadedfile import SimpleUploadedFile
from rest_framework.test import APIClient

from apps.transparencia_financeira.models import (
    CategoriaFinanceira,
    MovimentacaoFinanceira,
    TipoMovimentacaoChoices,
    TipoRecursoChoices,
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


@pytest.fixture
def categoria(db):
    return CategoriaFinanceira.objects.create(
        nome="Doacoes", tipo_movimentacao=TipoMovimentacaoChoices.RECEITA
    )


def _mov(categoria, **kwargs):
    defaults = {
        "titulo": "Movimentacao",
        "categoria": categoria,
        "tipo_movimentacao": TipoMovimentacaoChoices.RECEITA,
        "tipo_recurso": TipoRecursoChoices.FINANCEIRO,
        "data_movimentacao": "2024-05-10",
    }
    defaults.update(kwargs)
    return MovimentacaoFinanceira.objects.create(**defaults)


@pytest.mark.django_db
def test_public_lista_apenas_ativos_e_visiveis(client, categoria):
    _mov(categoria, titulo="Visivel")
    _mov(categoria, titulo="Oculto", visivel_publicamente=False)
    _mov(categoria, titulo="Inativo", ativo=False)

    resp = client.get("/api/v1/transparencia-financeira/movimentacoes/")

    assert resp.status_code == 200
    titulos = [m["titulo"] for m in resp.json()]
    assert titulos == ["Visivel"]


@pytest.mark.django_db
def test_public_filtra_por_ano(client, categoria):
    _mov(categoria, titulo="Em 2024", data_movimentacao="2024-05-10")
    _mov(categoria, titulo="Em 2023", data_movimentacao="2023-05-10")

    resp = client.get("/api/v1/transparencia-financeira/movimentacoes/", {"ano": 2024})

    titulos = [m["titulo"] for m in resp.json()]
    assert titulos == ["Em 2024"]


@pytest.mark.django_db
def test_public_filtra_por_tipo_recurso(client, categoria):
    _mov(categoria, titulo="Fin", tipo_recurso=TipoRecursoChoices.FINANCEIRO)
    _mov(categoria, titulo="Mat", tipo_recurso=TipoRecursoChoices.MATERIAL)

    resp = client.get(
        "/api/v1/transparencia-financeira/movimentacoes/",
        {"tipo_recurso": TipoRecursoChoices.MATERIAL},
    )

    titulos = [m["titulo"] for m in resp.json()]
    assert titulos == ["Mat"]


@pytest.mark.django_db
def test_download_comprovante_redireciona(client, categoria):
    movimentacao = _mov(
        categoria,
        comprovante=SimpleUploadedFile(
            "nota.pdf", b"x", content_type="application/pdf"
        ),
    )

    resp = client.get(
        f"/api/v1/transparencia-financeira/movimentacoes/"
        f"{movimentacao.id}/download-comprovante/"
    )

    assert resp.status_code == 302
    assert "transparencia-financeira/" in resp["Location"]


@pytest.mark.django_db
def test_download_comprovante_oculto_404(client, categoria):
    movimentacao = _mov(
        categoria,
        visivel_publicamente=False,
        comprovante=SimpleUploadedFile(
            "nota.pdf", b"x", content_type="application/pdf"
        ),
    )

    resp = client.get(
        f"/api/v1/transparencia-financeira/movimentacoes/"
        f"{movimentacao.id}/download-comprovante/"
    )

    assert resp.status_code == 404


@pytest.mark.django_db
def test_admin_sem_jwt_nao_acessa(client):
    resp = client.get("/api/v1/admin/transparencia-financeira/movimentacoes/")

    assert resp.status_code == 401


@pytest.mark.django_db
def test_admin_sem_is_staff_403(client, comum_user):
    client.force_authenticate(user=comum_user)

    resp = client.get("/api/v1/admin/transparencia-financeira/movimentacoes/")

    assert resp.status_code == 403


@pytest.mark.django_db
def test_admin_cria_movimentacao_retorna_id_e_total(client, staff_user, categoria):
    client.force_authenticate(user=staff_user)

    resp = client.post(
        "/api/v1/admin/transparencia-financeira/movimentacoes/",
        {
            "titulo": "Cestas",
            "categoria": categoria.id,
            "tipo_movimentacao": TipoMovimentacaoChoices.RECEITA,
            "tipo_recurso": TipoRecursoChoices.MATERIAL,
            "valor_unitario": "25.00",
            "quantidade": "20",
            "data_movimentacao": "2024-01-01",
        },
        format="json",
    )

    assert resp.status_code == 201
    body = resp.json()
    assert "id" in body
    assert "criado_em" in body
    assert body["valor_total"] == "500.00"


@pytest.mark.django_db
def test_admin_upload_comprovante_substitui(client, staff_user, categoria):
    client.force_authenticate(user=staff_user)
    movimentacao = _mov(categoria)

    resp = client.patch(
        f"/api/v1/admin/transparencia-financeira/movimentacoes/"
        f"{movimentacao.id}/upload-comprovante/",
        {
            "comprovante": SimpleUploadedFile(
                "nota.pdf", b"x", content_type="application/pdf"
            )
        },
        format="multipart",
    )

    assert resp.status_code == 200
    movimentacao.refresh_from_db()
    assert bool(movimentacao.comprovante) is True


@pytest.mark.django_db
def test_admin_destroy_faz_soft_delete(client, staff_user, categoria):
    client.force_authenticate(user=staff_user)
    movimentacao = _mov(categoria)

    resp = client.delete(
        f"/api/v1/admin/transparencia-financeira/movimentacoes/{movimentacao.id}/"
    )

    assert resp.status_code == 204
    movimentacao.refresh_from_db()
    assert movimentacao.ativo is False
