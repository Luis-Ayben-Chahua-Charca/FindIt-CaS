def test_register_contract_and_auth(client):
    unauthenticated = client.post("/api/objetos", json={
        "nombre": "Objeto", "categoria": "otro", "tipo": "perdido",
        "lugar": "Patio", "fecha_suceso": "2026-12-09",
    })
    assert unauthenticated.status_code == 401

    response = client.post("/api/objetos",
        headers={"X-University-Session": "universidad-test"},
        json={
            "nombre": "Objeto", "categoria": "otro", "tipo": "perdido",
            "lugar": "Patio", "fecha_suceso": "2026-12-09",
        })
    assert response.status_code == 201
