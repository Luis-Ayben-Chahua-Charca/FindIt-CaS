def test_description_acceptance_flow(client):
    headers = {"X-University-Session": "universidad-test"}
    created = client.post("/api/objetos", headers=headers, json={
        "nombre": "Cargador",
        "categoria": "electronico",
        "tipo": "perdido",
        "lugar": "Laboratorio",
        "fecha_suceso": "2026-12-09",
    }).json()
    response = client.patch(
        f"/api/objetos/{created['id']}",
        headers=headers,
        json={"descripcion": "Negro, marca Lenovo, cable corto"},
    )
    assert response.status_code == 200
    assert response.json()["descripcion"] == "Negro, marca Lenovo, cable corto"
