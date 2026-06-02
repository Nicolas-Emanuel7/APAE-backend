from decimal import Decimal

from django.http import Http404

from .models import CategoriaFinanceira, MovimentacaoFinanceira


class CategoriaFinanceiraService:

    @staticmethod
    def create(validated_data: dict) -> CategoriaFinanceira:
        validated_data["ativo"] = True
        return CategoriaFinanceira.objects.create(**validated_data)

    @staticmethod
    def soft_delete(categoria: CategoriaFinanceira) -> None:
        categoria.ativo = False
        categoria.save()


class MovimentacaoFinanceiraService:

    @staticmethod
    def calcular_valor_total(valor_unitario, quantidade):
        if valor_unitario is None or quantidade is None:
            return None
        total = Decimal(valor_unitario) * Decimal(quantidade)
        return total.quantize(Decimal("0.01"))

    @staticmethod
    def create(validated_data: dict) -> MovimentacaoFinanceira:
        validated_data["valor_total"] = (
            MovimentacaoFinanceiraService.calcular_valor_total(
                validated_data.get("valor_unitario"),
                validated_data.get("quantidade"),
            )
        )
        validated_data["ativo"] = True
        return MovimentacaoFinanceira.objects.create(**validated_data)

    @staticmethod
    def update(
        movimentacao: MovimentacaoFinanceira, validated_data: dict
    ) -> MovimentacaoFinanceira:
        for campo, valor in validated_data.items():
            setattr(movimentacao, campo, valor)
        movimentacao.valor_total = MovimentacaoFinanceiraService.calcular_valor_total(
            movimentacao.valor_unitario,
            movimentacao.quantidade,
        )
        movimentacao.save()
        return movimentacao

    @staticmethod
    def soft_delete(movimentacao: MovimentacaoFinanceira) -> None:
        movimentacao.ativo = False
        movimentacao.save()

    @staticmethod
    def definir_comprovante(
        movimentacao: MovimentacaoFinanceira, arquivo
    ) -> MovimentacaoFinanceira:
        movimentacao.comprovante = arquivo
        movimentacao.save()
        return movimentacao

    @staticmethod
    def resolver_download(movimentacao: MovimentacaoFinanceira) -> str:
        if not movimentacao.comprovante:
            raise Http404("Comprovante nao disponivel.")
        return movimentacao.comprovante.url
