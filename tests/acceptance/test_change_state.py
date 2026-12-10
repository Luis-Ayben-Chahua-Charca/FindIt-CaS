def test_change_state_acceptance_flow(client):
    headers = {"X-University-Session": "universidad-test"}
    created = client.post("/api/objetos", headers=headers, json={
        "nombre": "Libro",
        "categoria": "documento",
        "tipo": "perdido",
        "lugar": "Aula",
        "fecha_suceso": "2026-12-09",
    }).json()
    found = client.patch(
        f"/api/objetos/{created['id']}/estado",
        headers=headers,
        json={"estado": "ENCONTRADO"},
    )
    assert found.status_code == 200
    final = client.patch(
        f"/api/objetos/{created['id']}/estado",
        headers=headers,
        json={"estado": "FINALIZADO", "motivo_final": "RECLAMADO"},
    )
    assert final.status_code == 200
    assert len(final.json()["historial"]) == 2
    assert final.json()["motivo_final"] == "RECLAMADO"
