# pylint: disable=redefined-outer-name
import pytest
from django.contrib.auth import get_user_model
from rest_framework.test import APIClient

from apps.transparencia_documental.models import (
    TipoDocumentoChoices,
    TransparenciaCategoria,
    TransparenciaDocumento,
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
    return TransparenciaCategoria.objects.create(nome="Editais", ordem_exibicao=1)


def _doc(categoria, **kwargs):
    defaults = {
        "titulo": "Documento",
        "categoria": categoria,
        "tipo_documento": TipoDocumentoChoices.LINK,
        "url_link": "https://example.com/doc",
    }
    defaults.update(kwargs)
    return TransparenciaDocumento.objects.create(**defaults)


@pytest.mark.django_db
def test_public_lista_apenas_ativos_e_visiveis(client, categoria):
    _doc(categoria, titulo="Visivel")
    _doc(categoria, titulo="Oculto", visivel_publicamente=False)
    _doc(categoria, titulo="Inativo", ativo=False)

    resp = client.get("/api/v1/transparencia/documentos/")

    assert resp.status_code == 200
    titulos = [d["titulo"] for d in resp.json()]
    assert titulos == ["Visivel"]


@pytest.mark.django_db
def test_download_link_redireciona(client, categoria):
    documento = _doc(categoria, url_link="https://example.com/edital")

    resp = client.get(f"/api/v1/transparencia/documentos/{documento.id}/download/")

    assert resp.status_code == 302
    assert resp["Location"] == "https://example.com/edital"


@pytest.mark.django_db
def test_download_documento_oculto_404(client, categoria):
    documento = _doc(categoria, visivel_publicamente=False)

    resp = client.get(f"/api/v1/transparencia/documentos/{documento.id}/download/")

    assert resp.status_code == 404


@pytest.mark.django_db
def test_admin_sem_jwt_nao_acessa(client):
    resp = client.get("/api/v1/admin/transparencia/documentos/")

    assert resp.status_code == 401


@pytest.mark.django_db
def test_admin_sem_is_staff_403(client, comum_user):
    client.force_authenticate(user=comum_user)

    resp = client.get("/api/v1/admin/transparencia/documentos/")

    assert resp.status_code == 403


@pytest.mark.django_db
def test_admin_cria_documento(client, staff_user, categoria):
    client.force_authenticate(user=staff_user)

    resp = client.post(
        "/api/v1/admin/transparencia/documentos/",
        {
            "titulo": "Novo Edital",
            "categoria": categoria.id,
            "tipo_documento": TipoDocumentoChoices.LINK,
            "url_link": "https://example.com/novo",
        },
        format="json",
    )

    assert resp.status_code == 201
    assert TransparenciaDocumento.objects.filter(titulo="Novo Edital").exists()


@pytest.mark.django_db
def test_admin_destroy_faz_soft_delete(client, staff_user, categoria):
    client.force_authenticate(user=staff_user)
    documento = _doc(categoria)

    resp = client.delete(f"/api/v1/admin/transparencia/documentos/{documento.id}/")

    assert resp.status_code == 204
    documento.refresh_from_db()
    assert documento.ativo is False


@pytest.mark.django_db
def test_admin_lista_categorias(client, staff_user, categoria):
    client.force_authenticate(user=staff_user)

    resp = client.get("/api/v1/admin/transparencia/categorias/")

    assert resp.status_code == 200
