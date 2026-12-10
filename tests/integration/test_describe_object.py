def test_add_and_edit_description(client):
    headers = {"X-University-Session": "universidad-test"}
    created = client.post("/api/objetos", headers=headers, json={
        "nombre": "Audífonos", "categoria": "electronico", "tipo": "perdido",
        "lugar": "Laboratorio", "fecha_suceso": "2026-12-09",
    }).json()
    edited = client.patch(
        f"/api/objetos/{created['id']}",
        headers=headers,
        json={"descripcion": "Negros, marca Sony, estuche azul"},
    )
    assert edited.status_code == 200
    assert edited.json()["descripcion"] == "Negros, marca Sony, estuche azul"
    detail = client.get(f"/api/objetos/{created['id']}", headers=headers)
    assert detail.json()["descripcion"] == "Negros, marca Sony, estuche azul"
