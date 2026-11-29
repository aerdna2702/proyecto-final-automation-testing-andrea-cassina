"""
Módulo de pruebas API E2E: Ciclo de vida completo de un Post (POST -> PATCH -> DELETE).
"""

import pytest
import requests
import time
from faker import Faker

@pytest.mark.api
@pytest.mark.e2e
def test_post_lifecycle(posts_url, post_by_id_url):
    """
    Test E2E del ciclo de vida completo de un post
    1. CREATE (POST) -> 2. UPDATE (PATCH) -> 3. DELETE
    """
    fake = Faker("es_ES")
    start_time = time.time()

    # 1. CREATE - Crear post con Faker y guardar el id (POST)
    create_payload = {
        'title': fake.sentence(nb_words=5).rstrip("."),
        'body': fake.paragraph(nb_sentences=2),
        'userId': fake.random_int(1, 5),
    }

    r_post = requests.post(posts_url, json=create_payload, timeout=10)

    # Nivel 1: Status code
    assert r_post.status_code == 201, f"Se esperaba 201, se obtuvo {r_post.status_code}"

    # Nivel 2: Cabeceras
    assert "application/json" in r_post.headers["Content-Type"]

    # Nivel 3: Estructura y tipos de datos
    created_post = r_post.json()
    expected_fields = {"id", "title", "body", "userId"}
    assert expected_fields <= set(created_post.keys()), "POST no delvolvió todos los campos esperados."
    assert isinstance(created_post["id"], int)
    assert isinstance(created_post["title"], str)
    assert isinstance(created_post["body"], str)
    assert isinstance(created_post["userId"], int)

    # Nivel 4: Contenido
    assert created_post["title"] == create_payload["title"], "POST no actualizó el título."
    assert created_post["body"] == create_payload["body"], "POST no actualizó el contenido."

    # Nivel 5: Performance (tiempo de repuesta)
    assert r_post.elapsed.total_seconds() < 5.0, "POST demasiado lento."

    # Guardamos el ID generado para usarlo en PATCH y DELETE
    post_id = created_post["id"]
    url_post = post_by_id_url(post_id)
    print(f"\n✅ POST creado con ID: {post_id}")


    # 2. UPDATE - Actualizar título (PATCH)
    update_payload = {"title": "Título actualizado por QA"}
    r_patch = requests.patch(url_post, json=update_payload, timeout=10)

    # Nivel 1: Status code específico para PUT
    assert r_patch.status_code == 200, f"Se esperaba 200, se obtuvo {r_patch.status_code}"

    # Nivel 2: Cabeceras - debe devolver JSON
    assert 'application/json' in r_patch.headers['Content-Type']

    # Nivel 3: Estructura - debe mantener campos originales + actualizados
    updated_post = r_patch.json()
    assert {"title"} <= set(updated_post.keys())
    assert isinstance(updated_post["title"],str)
    print(f"✅ PATCH actualizado: {updated_post["title"]}")

    # Nivel 4: Contenido específico de PATCH - el título debe coincidir con el payload enviado
    assert updated_post['title'] == update_payload['title'], "PATCH no actualizó el campo enviado."
    
    # Nivel 5: Performance - PATCH debe ser más rápido que PUT
    assert r_patch.elapsed.total_seconds() < 5, "PATCH debería ser más rápido." 


# 3. DELETE - Eliminar post y validar 200
    r_delete = requests.delete(url_post, timeout=10)

    assert r_delete.status_code == 200, f"Se eperaba 200 se obtuvo {r_delete.status_code}"
    deleted_r = r_delete.json()
    assert deleted_r == {} or 'id' not in deleted_r or deleted_r['id'] is None

    print(f"✅ DELETE Completado - Post eliminado.")
    

    # Nivel 1: Status code - puede variar según la API
    assert r_delete.status_code in [200, 204], f"DELETE devolvió {r_delete.status_code}, esperado 200 o 204."

    # Nivel 2: Cabeceras especificas de DELETE
    if r_delete.status_code == 204:
        assert r_delete.headers.get('Content_Length') == '0', "204 no debe tener conteido."

    # Nivel 3: Estructura - cuerpo vacío o confirmación
    if r_delete.status_code == 200:
        delete_r = r_delete.json()
        # JSONPlaceholder devvuele objeto vacío o con campos null
        assert delete_r == {} or all (v is None for v in delete_r.values()), "DELETE debe vaciar el recurso."

    # Nivel 4: Contenido - Verificar que no hay datos del recurso original
    if r_delete.text: # Si hay contenido
        delete_r = r_delete.json()
        assert delete_r.get('id') != 1 or delete_r.get('id') is None, "El recurso no fue eliminado."

    # Nivel 5: Performance - DELETE debe ser la operación más rápida
    assert r_delete.elapsed.total_seconds() < 5.0, "DELETE demasiado lento."

    total_time = time.time() - start_time
    assert total_time < 10.0, f"El flujo tardó {total_time:.2f}s"