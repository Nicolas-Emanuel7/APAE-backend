# pylint: disable=redefined-outer-name
import pytest

from apps.galeria.filters import GaleriaItemFilter
from apps.galeria.models import GaleriaItem, TipoEventoChoices


@pytest.fixture
def itens(db):
    GaleriaItem.objects.create(
        titulo="Festa de Natal",
        data_evento="2024-12-20",
        tipo_evento=TipoEventoChoices.COMEMORACAO,
        destaque=True,
    )
    GaleriaItem.objects.create(
        titulo="Oficina de Arte",
        data_evento="2024-03-15",
        tipo_evento=TipoEventoChoices.OFICINA,
        destaque=False,
    )
    GaleriaItem.objects.create(
        titulo="Campanha Antiga",
        data_evento="2023-07-10",
        tipo_evento=TipoEventoChoices.CAMPANHA,
        destaque=False,
    )


def _filtrar(dados):
    f = GaleriaItemFilter(dados, queryset=GaleriaItem.objects.all())
    return list(f.qs.values_list("titulo", flat=True))


@pytest.mark.django_db
def test_filtra_por_tipo_evento(itens):
    assert _filtrar({"tipo_evento": TipoEventoChoices.OFICINA}) == ["Oficina de Arte"]


@pytest.mark.django_db
def test_filtra_por_destaque(itens):
    assert _filtrar({"destaque": True}) == ["Festa de Natal"]


@pytest.mark.django_db
def test_filtra_por_ano(itens):
    resultado = _filtrar({"ano": 2023})
    assert resultado == ["Campanha Antiga"]


@pytest.mark.django_db
def test_filtra_por_mes(itens):
    resultado = _filtrar({"mes": 3})
    assert resultado == ["Oficina de Arte"]


@pytest.mark.django_db
def test_filtra_por_periodo(itens):
    resultado = _filtrar({"data_inicio": "2024-01-01", "data_fim": "2024-06-30"})
    assert resultado == ["Oficina de Arte"]


@pytest.mark.django_db
def test_busca_textual_por_titulo(itens):
    resultado = _filtrar({"busca": "festa"})
    assert resultado == ["Festa de Natal"]
