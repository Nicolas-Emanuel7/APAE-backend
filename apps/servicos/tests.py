import pytest

from apps.servicos.models import Servico
from apps.servicos.services import ServicoService


@pytest.mark.django_db
def test_create_servico_define_ativo_true():
    servico = ServicoService.create(
        {
            "titulo": "Psicologia",
            "descricao": "Atendimento psicologico.",
            "ordem_exibicao": 1,
        }
    )

    assert servico.pk is not None
    assert servico.ativo is True


@pytest.mark.django_db
def test_soft_delete_define_ativo_false():
    servico = Servico.objects.create(
        titulo="Fonoaudiologia",
        descricao="Atendimento fonoaudiologico.",
        ordem_exibicao=2,
    )

    ServicoService.soft_delete(servico)
    servico.refresh_from_db()

    assert servico.ativo is False
