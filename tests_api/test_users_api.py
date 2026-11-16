"""
Módulo de pruebas API: Usuarios de ReqRes.
"""

import pytest
import requests

URL = "https://reqres.in/api/users?page=1"

@pytest.mark.api

def test_get_users():
    r = requests.get(URL)

    assert r.status_code == 200 # éxito

    data = r.json()
    usuarios = data["data"]

    assert len(usuarios) > 0 # al menos un usuario

    claves_esperadas = {"id", "email", "first_name", "last_name"}

    for usuario in usuarios:
        for clave in claves_esperadas:
            assert clave in usuario, f"Falta la clave '{clave}' en el usuario {usuario['id']}"
