# pylint: disable=redefined-outer-name
import pytest
from django.core.files.uploadedfile import SimpleUploadedFile

from apps.doacoes.models import (
    ConfiguracaoPix,
    PrioridadeChoices,
    TipoChaveChoices,
    TipoMeioDoacaoChoices,
)
from apps.doacoes.services import (
    ConfiguracaoPixService,
    MeioDoacaoService,
    NecessidadeDoacaoService,
)


def _pix_data(**kwargs):
    data = {
        "nome_recebedor": "APAE",
        "banco": "Banco X",
        "chave_pix": "apae@example.com",
        "tipo_chave": TipoChaveChoices.EMAIL,
        "codigo_pix_copia_cola": "00020126...",
    }
    data.update(kwargs)
    return data


@pytest.mark.django_db
def test_pix_create_forca_ativo_e_desativa_anteriores():
    primeira = ConfiguracaoPixService.create(_pix_data(nome_recebedor="Antiga"))
    segunda = ConfiguracaoPixService.create(_pix_data(nome_recebedor="Nova"))

    primeira.refresh_from_db()
    segunda.refresh_from_db()

    assert segunda.ativo is True
    assert primeira.ativo is False
    assert ConfiguracaoPix.objects.filter(ativo=True).count() == 1


@pytest.mark.django_db
def test_pix_update_ativando_desativa_outras():
    primeira = ConfiguracaoPixService.create(_pix_data(nome_recebedor="Primeira"))
    segunda = ConfiguracaoPixService.create(_pix_data(nome_recebedor="Segunda"))

    ConfiguracaoPixService.update(primeira, {"ativo": True})
    segunda.refresh_from_db()

    assert primeira.ativo is True
    assert segunda.ativo is False
    assert ConfiguracaoPix.objects.filter(ativo=True).count() == 1


@pytest.mark.django_db
def test_pix_definir_qr_code_substitui():
    pix = ConfiguracaoPixService.create(_pix_data())

    arquivo = SimpleUploadedFile("qr.png", b"x", content_type="image/png")
    ConfiguracaoPixService.definir_qr_code(pix, arquivo)
    pix.refresh_from_db()

    assert bool(pix.qr_code_imagem) is True
    assert "doacoes/pix/" in pix.qr_code_imagem.url


@pytest.mark.django_db
def test_pix_soft_delete():
    pix = ConfiguracaoPixService.create(_pix_data())

    ConfiguracaoPixService.soft_delete(pix)
    pix.refresh_from_db()

    assert pix.ativo is False


@pytest.mark.django_db
def test_meio_create_forca_ativo_e_soft_delete():
    meio = MeioDoacaoService.create(
        {
            "nome": "Conta",
            "tipo": TipoMeioDoacaoChoices.CONTA_BANCARIA,
            "descricao": "d",
        }
    )

    assert meio.ativo is True

    MeioDoacaoService.soft_delete(meio)
    meio.refresh_from_db()

    assert meio.ativo is False


@pytest.mark.django_db
def test_necessidade_create_forca_ativo_e_soft_delete():
    necessidade = NecessidadeDoacaoService.create(
        {
            "titulo": "Fraldas",
            "descricao": "d",
            "prioridade": PrioridadeChoices.URGENTE,
        }
    )

    assert necessidade.ativo is True

    NecessidadeDoacaoService.soft_delete(necessidade)
    necessidade.refresh_from_db()

    assert necessidade.ativo is False
