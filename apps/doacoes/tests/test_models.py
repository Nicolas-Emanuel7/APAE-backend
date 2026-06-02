import pytest

from apps.doacoes.models import (
    ConfiguracaoPix,
    MeioDoacao,
    NecessidadeDoacao,
    PrioridadeChoices,
    TipoChaveChoices,
    TipoMeioDoacaoChoices,
)


@pytest.mark.django_db
def test_configuracao_pix_defaults_e_str():
    pix = ConfiguracaoPix.objects.create(
        nome_recebedor="APAE",
        banco="Banco X",
        chave_pix="apae@example.com",
        tipo_chave=TipoChaveChoices.EMAIL,
        codigo_pix_copia_cola="00020126...",
    )

    assert pix.ativo is True
    assert str(pix) == "APAE"


@pytest.mark.django_db
def test_meio_doacao_ordering_e_str():
    MeioDoacao.objects.create(
        nome="Segundo",
        tipo=TipoMeioDoacaoChoices.LINK_EXTERNO,
        descricao="d",
        ordem_exibicao=2,
    )
    MeioDoacao.objects.create(
        nome="Primeiro",
        tipo=TipoMeioDoacaoChoices.CONTA_BANCARIA,
        descricao="d",
        ordem_exibicao=1,
    )

    nomes = list(MeioDoacao.objects.values_list("nome", flat=True))

    assert nomes == ["Primeiro", "Segundo"]


@pytest.mark.django_db
def test_necessidade_defaults_e_str():
    necessidade = NecessidadeDoacao.objects.create(
        titulo="Fraldas",
        descricao="Precisamos de fraldas",
        prioridade=PrioridadeChoices.ALTA,
    )

    assert necessidade.ativo is True
    assert str(necessidade) == "Fraldas"
