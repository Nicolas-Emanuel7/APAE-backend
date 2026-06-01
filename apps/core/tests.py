import pytest
from django.core.cache import cache
from rest_framework.test import APIClient


@pytest.mark.django_db
def test_login_throttle_retorna_429_apos_limite():
    cache.clear()
    client = APIClient()

    statuses = []
    for _ in range(11):
        resp = client.post(
            "/api/token/",
            {"username": "qualquer", "password": "invalida"},
        )
        statuses.append(resp.status_code)

    # As 10 primeiras passam pelo throttle (retornam 401 por credencial
    # invalida); a 11a estoura o limite de 10/minute.
    assert statuses[-1] == 429
    assert 429 not in statuses[:10]

    body = resp.json()
    assert "throttled" in body["detail"].lower()
