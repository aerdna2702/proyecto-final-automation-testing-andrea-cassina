"""
Módulo de pruebas API: Creación de usuarios (POST)
"""
import pytest
import requests
from datetime import datetime
from faker import Faker

CREATE_URL = "https://reqres.in/api/users"
faker = Faker()

CASOS_CREACION = [
    ({"name": faker.name(), "job": faker.job()})
    for _ in range(5)  # Generar 5 casos de prueba con datos aleatorios
]

@pytest.mark.api
@pytest.mark.parametrize("payload", CASOS_CREACION)
def test_create_user(payload):
    """
    Valida la creación de usuarios con datos aleatorios via POST.
    """
    r = requests.post(CREATE_URL, json=payload, timeout=10)

    assert r.status_code == 201 # Created

    data = r.json()
    año_actual = str(datetime.now().year)

    assert "createdAt" in data
    assert año_actual in data["createdAt"], f"El año actual {año_actual} no figura en la fecha de creación"

    assert data["name"] == payload["name"]
    assert data["job"] == payload["job"]