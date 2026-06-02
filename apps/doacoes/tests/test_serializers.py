# pylint: disable=redefined-outer-name
import pytest

from apps.doacoes.models import (
    ConfiguracaoPix,
    TipoChaveChoices,
)
from apps.doacoes.serializers import (
    AdminCreateConfiguracaoPixSerializer,
    AdminCreateMeioDoacaoSerializer,
    AdminCreateNecessidadeDoacaoSerializer,
    AdminUpdateConfiguracaoPixSerializer,
    ConfiguracaoPixAdminSerializer,
    ConfiguracaoPixPublicSerializer,
)

AUTO_FIELDS = ("id", "ativo", "criado_em", "atualizado_em")


def test_create_serializers_nao_expoem_auto_fields():
    for serializer_cls in (
        AdminCreateConfiguracaoPixSerializer,
        AdminCreateMeioDoacaoSerializer,
        AdminCreateNecessidadeDoacaoSerializer,
    ):
        campos = set(serializer_cls().fields.keys())
        for proibido in AUTO_FIELDS:
            assert proibido not in campos


def test_update_pix_nao_expoe_auto_fields():
    campos = set(AdminUpdateConfiguracaoPixSerializer().fields.keys())

    for proibido in AUTO_FIELDS:
        assert proibido not in campos


@pytest.mark.django_db
def test_admin_pix_serializer_expoe_ativo_e_timestamps():
    pix = ConfiguracaoPix.objects.create(
        nome_recebedor="APAE",
        banco="Banco X",
        chave_pix="apae@example.com",
        tipo_chave=TipoChaveChoices.EMAIL,
        codigo_pix_copia_cola="00020126...",
    )

    data = ConfiguracaoPixAdminSerializer(pix).data

    assert data["ativo"] is True
    assert "criado_em" in data
    assert "atualizado_em" in data


@pytest.mark.django_db
def test_public_pix_serializer_nao_expoe_ativo_nem_timestamps():
    pix = ConfiguracaoPix.objects.create(
        nome_recebedor="APAE",
        banco="Banco X",
        chave_pix="apae@example.com",
        tipo_chave=TipoChaveChoices.EMAIL,
        codigo_pix_copia_cola="00020126...",
    )

    data = ConfiguracaoPixPublicSerializer(pix).data

    assert "ativo" not in data
    assert "criado_em" not in data
    assert data["chave_pix"] == "apae@example.com"
