# pylint: disable=redefined-outer-name
from decimal import Decimal

import pytest

from apps.transparencia_financeira.models import (
    CategoriaFinanceira,
    MovimentacaoFinanceira,
    TipoMovimentacaoChoices,
    TipoRecursoChoices,
)
from apps.transparencia_financeira.serializers import (
    AdminCreateCategoriaFinanceiraSerializer,
    AdminCreateMovimentacaoFinanceiraSerializer,
    MovimentacaoFinanceiraAdminSerializer,
    MovimentacaoFinanceiraPublicSerializer,
)


@pytest.fixture
def categoria(db):
    return CategoriaFinanceira.objects.create(
        nome="Doacoes", tipo_movimentacao=TipoMovimentacaoChoices.RECEITA
    )


def test_create_categoria_nao_expoe_auto_fields():
    campos = set(AdminCreateCategoriaFinanceiraSerializer().fields.keys())

    assert "id" not in campos
    assert "ativo" not in campos
    assert "criado_em" not in campos
    assert "atualizado_em" not in campos


def test_create_movimentacao_nao_expoe_auto_fields_nem_valor_total():
    campos = set(AdminCreateMovimentacaoFinanceiraSerializer().fields.keys())

    for proibido in ("id", "ativo", "criado_em", "atualizado_em", "valor_total"):
        assert proibido not in campos


@pytest.mark.django_db
def test_create_movimentacao_valido(categoria):
    serializer = AdminCreateMovimentacaoFinanceiraSerializer(
        data={
            "titulo": "Cestas",
            "categoria": categoria.id,
            "tipo_movimentacao": TipoMovimentacaoChoices.RECEITA,
            "tipo_recurso": TipoRecursoChoices.MATERIAL,
            "valor_unitario": "25.00",
            "quantidade": "20",
            "data_movimentacao": "2024-01-01",
        }
    )

    assert serializer.is_valid(), serializer.errors


@pytest.mark.django_db
def test_public_serializer_nao_expoe_comprovante(categoria):
    movimentacao = MovimentacaoFinanceira.objects.create(
        titulo="Cestas",
        categoria=categoria,
        tipo_movimentacao=TipoMovimentacaoChoices.RECEITA,
        tipo_recurso=TipoRecursoChoices.MATERIAL,
        data_movimentacao="2024-01-01",
    )

    data = MovimentacaoFinanceiraPublicSerializer(movimentacao).data

    assert "comprovante" not in data
    assert "ativo" not in data
    assert data["tem_comprovante"] is False


@pytest.mark.django_db
def test_admin_serializer_expoe_ativo_e_total(categoria):
    movimentacao = MovimentacaoFinanceira.objects.create(
        titulo="Cestas",
        categoria=categoria,
        tipo_movimentacao=TipoMovimentacaoChoices.RECEITA,
        tipo_recurso=TipoRecursoChoices.MATERIAL,
        valor_total=Decimal("500.00"),
        data_movimentacao="2024-01-01",
    )

    data = MovimentacaoFinanceiraAdminSerializer(movimentacao).data

    assert data["ativo"] is True
    assert "criado_em" in data
    assert "comprovante" in data
    assert data["valor_total"] == "500.00"
