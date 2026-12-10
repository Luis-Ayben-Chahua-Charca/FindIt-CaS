from app.models.enums import ObjectState


def test_register_lost_and_found_objects(client):
    headers = {"X-University-Session": "universidad-test"}
    lost = client.post("/api/objetos", headers=headers, json={
        "nombre": "Celular", "categoria": "electronico", "tipo": "perdido",
        "lugar": "Biblioteca", "fecha_suceso": "2026-12-09",
    })
    found = client.post("/api/objetos", headers=headers, json={
        "nombre": "Carnet", "categoria": "documento", "tipo": "encontrado",
        "lugar": "Aula", "fecha_suceso": "2026-12-10",
    })
    assert lost.status_code == 201
    assert found.status_code == 201
    assert lost.json()["id"]
    assert lost.json()["estado"] == ObjectState.PERDIDO.value
    assert found.json()["estado"] == ObjectState.ENCONTRADO.value
    assert lost.json()["fecha_registro"]


def test_reject_missing_registration_fields(client):
    response = client.post("/api/objetos", headers={"X-University-Session": "test"}, json={
        "nombre": "Objeto",
    })
    assert response.status_code == 400
    assert "no son válidos" in response.json()["detail"]
