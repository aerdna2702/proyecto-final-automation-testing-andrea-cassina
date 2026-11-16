"""
Módulo de pruebas API: Autenticación y Login (POST)
"""

import pytest
import requests

LOGIN_URL = "https://reqres.in/api/login"

CASOS_LOGIN = [
    # Caso de prueba 1: Login exitoso
    ({"email": "eve.holt@reqres.in", "password": "cityslicka"}, 200, "token"),

    # Caso de prueba 2: Login fallido (sin contraseña)
    ({"email": "eve.holt@reqres.in"}, 400, "error")
]

@pytest.mark.api
@pytest.mark.parametrize("payload, status_esperado, clave_esperada", CASOS_LOGIN)
def test_login(payload, status_esperado, clave_esperada):
    resp = requests.post(LOGIN_URL, json=payload)
    assert resp.status_code == status_esperado
    data = resp.json()
    assert clave_esperada in data