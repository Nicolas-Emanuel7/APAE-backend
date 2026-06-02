import pytest
from django.db.models import ProtectedError

from apps.transparencia_financeira.models import (
    CategoriaFinanceira,
    MovimentacaoFinanceira,
    TipoMovimentacaoChoices,
    TipoRecursoChoices,
)


@pytest.mark.django_db
def test_categoria_default_ativo_true():
    categoria = CategoriaFinanceira.objects.create(
        nome="Doacoes", tipo_movimentacao=TipoMovimentacaoChoices.RECEITA
    )

    assert categoria.pk is not None
    assert categoria.ativo is True
    assert str(categoria) == "Doacoes"


@pytest.mark.django_db
def test_movimentacao_default_ativo_true_e_str():
    categoria = CategoriaFinanceira.objects.create(
        nome="Energia", tipo_movimentacao=TipoMovimentacaoChoices.DESPESA
    )
    movimentacao = MovimentacaoFinanceira.objects.create(
        titulo="Conta de luz",
        categoria=categoria,
        tipo_movimentacao=TipoMovimentacaoChoices.DESPESA,
        tipo_recurso=TipoRecursoChoices.FINANCEIRO,
        data_movimentacao="2024-05-01",
    )

    assert movimentacao.ativo is True
    assert movimentacao.visivel_publicamente is True
    assert str(movimentacao) == "Conta de luz"


@pytest.mark.django_db
def test_categoria_ordering_por_ordem_exibicao():
    CategoriaFinanceira.objects.create(
        nome="B", tipo_movimentacao=TipoMovimentacaoChoices.RECEITA, ordem_exibicao=2
    )
    CategoriaFinanceira.objects.create(
        nome="A", tipo_movimentacao=TipoMovimentacaoChoices.RECEITA, ordem_exibicao=1
    )

    nomes = list(CategoriaFinanceira.objects.values_list("nome", flat=True))

    assert nomes == ["A", "B"]


@pytest.mark.django_db
def test_movimentacao_ordering_por_data_desc():
    categoria = CategoriaFinanceira.objects.create(
        nome="Doacoes", tipo_movimentacao=TipoMovimentacaoChoices.RECEITA
    )
    MovimentacaoFinanceira.objects.create(
        titulo="Antiga",
        categoria=categoria,
        tipo_movimentacao=TipoMovimentacaoChoices.RECEITA,
        tipo_recurso=TipoRecursoChoices.FINANCEIRO,
        data_movimentacao="2020-01-01",
    )
    MovimentacaoFinanceira.objects.create(
        titulo="Recente",
        categoria=categoria,
        tipo_movimentacao=TipoMovimentacaoChoices.RECEITA,
        tipo_recurso=TipoRecursoChoices.FINANCEIRO,
        data_movimentacao="2024-01-01",
    )

    titulos = list(MovimentacaoFinanceira.objects.values_list("titulo", flat=True))

    assert titulos == ["Recente", "Antiga"]


@pytest.mark.django_db
def test_movimentacao_related_name():
    categoria = CategoriaFinanceira.objects.create(
        nome="Doacoes", tipo_movimentacao=TipoMovimentacaoChoices.RECEITA
    )
    movimentacao = MovimentacaoFinanceira.objects.create(
        titulo="PIX",
        categoria=categoria,
        tipo_movimentacao=TipoMovimentacaoChoices.RECEITA,
        tipo_recurso=TipoRecursoChoices.FINANCEIRO,
        data_movimentacao="2024-01-01",
    )

    assert list(categoria.movimentacoes.all()) == [movimentacao]


@pytest.mark.django_db
def test_categoria_protect_impede_delete_com_movimentacoes():
    categoria = CategoriaFinanceira.objects.create(
        nome="Doacoes", tipo_movimentacao=TipoMovimentacaoChoices.RECEITA
    )
    MovimentacaoFinanceira.objects.create(
        titulo="PIX",
        categoria=categoria,
        tipo_movimentacao=TipoMovimentacaoChoices.RECEITA,
        tipo_recurso=TipoRecursoChoices.FINANCEIRO,
        data_movimentacao="2024-01-01",
    )

    with pytest.raises(ProtectedError):
        categoria.delete()
