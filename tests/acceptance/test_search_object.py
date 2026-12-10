def test_search_acceptance_flow(client):
    headers = {"X-University-Session": "universidad-test"}
    client.post("/api/objetos", headers=headers, json={
        "nombre": "Gafas azules",
        "categoria": "accesorio",
        "tipo": "encontrado",
        "lugar": "Biblioteca",
        "fecha_suceso": "2026-12-10",
    })
    response = client.get(
        "/api/objetos",
        headers=headers,
        params={"palabra_clave": "gafas", "categoria": "accesorio", "lugar": "Biblioteca"},
    )
    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["nombre"] == "Gafas azules"
