import django_filters

from .models import MovimentacaoFinanceira


class MovimentacaoFinanceiraFilter(django_filters.FilterSet):
    ano = django_filters.NumberFilter(
        field_name="data_movimentacao", lookup_expr="year"
    )
    mes = django_filters.NumberFilter(
        field_name="data_movimentacao", lookup_expr="month"
    )
    data_inicio = django_filters.DateFilter(
        field_name="data_movimentacao", lookup_expr="gte"
    )
    data_fim = django_filters.DateFilter(
        field_name="data_movimentacao", lookup_expr="lte"
    )

    class Meta:
        model = MovimentacaoFinanceira
        fields = ["categoria", "tipo_movimentacao", "tipo_recurso"]
