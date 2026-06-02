# pylint: disable=redefined-outer-name
from decimal import Decimal

import pytest
from django.core.files.uploadedfile import SimpleUploadedFile
from django.http import Http404

from apps.transparencia_financeira.models import (
    CategoriaFinanceira,
    MovimentacaoFinanceira,
    TipoMovimentacaoChoices,
    TipoRecursoChoices,
)
from apps.transparencia_financeira.services import (
    CategoriaFinanceiraService,
    MovimentacaoFinanceiraService,
)


@pytest.fixture
def categoria(db):
    return CategoriaFinanceira.objects.create(
        nome="Doacoes", tipo_movimentacao=TipoMovimentacaoChoices.RECEITA
    )


def test_calcular_valor_total_ambos_presentes():
    total = MovimentacaoFinanceiraService.calcular_valor_total(
        Decimal("10.00"), Decimal("3")
    )

    assert total == Decimal("30.00")


def test_calcular_valor_total_com_nulo_retorna_none():
    assert (
        MovimentacaoFinanceiraService.calcular_valor_total(None, Decimal("3")) is None
    )
    assert (
        MovimentacaoFinanceiraService.calcular_valor_total(Decimal("10"), None) is None
    )


@pytest.mark.django_db
def test_categoria_create_define_ativo_true():
    categoria = CategoriaFinanceiraService.create(
        {
            "nome": "Eventos",
            "tipo_movimentacao": TipoMovimentacaoChoices.RECEITA,
            "ordem_exibicao": 1,
        }
    )

    assert categoria.ativo is True


@pytest.mark.django_db
def test_categoria_soft_delete(categoria):
    CategoriaFinanceiraService.soft_delete(categoria)
    categoria.refresh_from_db()

    assert categoria.ativo is False


@pytest.mark.django_db
def test_movimentacao_create_calcula_total_e_ativo(categoria):
    movimentacao = MovimentacaoFinanceiraService.create(
        {
            "titulo": "Cestas",
            "categoria": categoria,
            "tipo_movimentacao": TipoMovimentacaoChoices.RECEITA,
            "tipo_recurso": TipoRecursoChoices.MATERIAL,
            "valor_unitario": Decimal("25.00"),
            "quantidade": Decimal("20"),
            "data_movimentacao": "2024-01-01",
        }
    )

    assert movimentacao.ativo is True
    assert movimentacao.valor_total == Decimal("500.00")


@pytest.mark.django_db
def test_movimentacao_create_sem_valor_mantem_total_none(categoria):
    movimentacao = MovimentacaoFinanceiraService.create(
        {
            "titulo": "Servico voluntario",
            "categoria": categoria,
            "tipo_movimentacao": TipoMovimentacaoChoices.RECEITA,
            "tipo_recurso": TipoRecursoChoices.SERVICO,
            "data_movimentacao": "2024-01-01",
        }
    )

    assert movimentacao.valor_total is None


@pytest.mark.django_db
def test_movimentacao_update_recalcula_total(categoria):
    movimentacao = MovimentacaoFinanceiraService.create(
        {
            "titulo": "Cestas",
            "categoria": categoria,
            "tipo_movimentacao": TipoMovimentacaoChoices.RECEITA,
            "tipo_recurso": TipoRecursoChoices.MATERIAL,
            "valor_unitario": Decimal("25.00"),
            "quantidade": Decimal("20"),
            "data_movimentacao": "2024-01-01",
        }
    )

    MovimentacaoFinanceiraService.update(movimentacao, {"quantidade": Decimal("10")})
    movimentacao.refresh_from_db()

    assert movimentacao.valor_total == Decimal("250.00")


@pytest.mark.django_db
def test_definir_comprovante_substitui(categoria):
    movimentacao = MovimentacaoFinanceira.objects.create(
        titulo="Cestas",
        categoria=categoria,
        tipo_movimentacao=TipoMovimentacaoChoices.RECEITA,
        tipo_recurso=TipoRecursoChoices.MATERIAL,
        data_movimentacao="2024-01-01",
    )

    arquivo = SimpleUploadedFile("nota.pdf", b"x", content_type="application/pdf")
    MovimentacaoFinanceiraService.definir_comprovante(movimentacao, arquivo)
    movimentacao.refresh_from_db()

    assert bool(movimentacao.comprovante) is True
    assert "transparencia-financeira/" in movimentacao.comprovante.url


@pytest.mark.django_db
def test_resolver_download_sem_arquivo_lanca_404(categoria):
    movimentacao = MovimentacaoFinanceira.objects.create(
        titulo="Cestas",
        categoria=categoria,
        tipo_movimentacao=TipoMovimentacaoChoices.RECEITA,
        tipo_recurso=TipoRecursoChoices.MATERIAL,
        data_movimentacao="2024-01-01",
    )

    with pytest.raises(Http404):
        MovimentacaoFinanceiraService.resolver_download(movimentacao)


@pytest.mark.django_db
def test_movimentacao_soft_delete(categoria):
    movimentacao = MovimentacaoFinanceira.objects.create(
        titulo="Cestas",
        categoria=categoria,
        tipo_movimentacao=TipoMovimentacaoChoices.RECEITA,
        tipo_recurso=TipoRecursoChoices.MATERIAL,
        data_movimentacao="2024-01-01",
    )

    MovimentacaoFinanceiraService.soft_delete(movimentacao)
    movimentacao.refresh_from_db()

    assert movimentacao.ativo is False
