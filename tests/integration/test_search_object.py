def test_combined_search_and_detail(client):
    headers = {"X-University-Session": "universidad-test"}
    first = client.post("/api/objetos", headers=headers, json={
        "nombre": "Llaves negras", "categoria": "accesorio", "tipo": "perdido",
        "lugar": "Cafetería", "fecha_suceso": "2026-12-09",
        "descripcion": "Tres llaves y llavero rojo",
    }).json()
    client.post("/api/objetos", headers=headers, json={
        "nombre": "Llaves verdes", "categoria": "accesorio", "tipo": "encontrado",
        "lugar": "Biblioteca", "fecha_suceso": "2026-12-10",
    })
    found = client.get(
        "/api/objetos",
        headers=headers,
        params={"palabra_clave": "llaves", "categoria": "accesorio", "lugar": "Cafetería"},
    )
    assert found.status_code == 200
    assert [item["id"] for item in found.json()] == [first["id"]]
    detail = client.get(f"/api/objetos/{first['id']}", headers=headers)
    assert detail.status_code == 200
    assert detail.json()["nombre"] == "Llaves negras"


def test_empty_search(client):
    response = client.get(
        "/api/objetos",
        headers={"X-University-Session": "universidad-test"},
        params={"palabra_clave": "no-existe"},
    )
    assert response.status_code == 200
    assert response.json() == []
