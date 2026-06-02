import django_filters

from .models import GaleriaItem


class GaleriaItemFilter(django_filters.FilterSet):
    ano = django_filters.NumberFilter(field_name="data_evento", lookup_expr="year")
    mes = django_filters.NumberFilter(field_name="data_evento", lookup_expr="month")
    data_inicio = django_filters.DateFilter(field_name="data_evento", lookup_expr="gte")
    data_fim = django_filters.DateFilter(field_name="data_evento", lookup_expr="lte")
    busca = django_filters.CharFilter(field_name="titulo", lookup_expr="icontains")

    class Meta:
        model = GaleriaItem
        fields = ["tipo_evento", "destaque"]
