def test_state_history_and_invalid_final_transition(client):
    headers = {"X-University-Session": "universidad-test"}
    created = client.post("/api/objetos", headers=headers, json={
        "nombre": "Tablet", "categoria": "electronico", "tipo": "perdido",
        "lugar": "Auditorio", "fecha_suceso": "2026-12-09",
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
        json={"estado": "FINALIZADO", "motivo_final": "DEVUELTO"},
    )
    assert final.status_code == 200
    history = final.json()["historial"]
    assert len(history) == 2
    assert history[0]["estado_anterior"] == "PERDIDO"
    assert history[-1]["estado_nuevo"] == "FINALIZADO"
    assert history[-1]["motivo_final"] == "DEVUELTO"

    invalid = client.patch(
        f"/api/objetos/{created['id']}/estado",
        headers=headers,
        json={"estado": "ENCONTRADO"},
    )
    assert invalid.status_code == 400


def test_lost_object_cannot_transition_directly_to_finalized(client):
    headers = {"X-University-Session": "universidad-test"}
    created = client.post("/api/objetos", headers=headers, json={
        "nombre": "Paraguas",
        "categoria": "otro",
        "tipo": "perdido",
        "lugar": "Entrada",
        "fecha_suceso": "2026-12-09",
    }).json()

    response = client.patch(
        f"/api/objetos/{created['id']}/estado",
        headers=headers,
        json={"estado": "FINALIZADO", "motivo_final": "DEVUELTO"},
    )

    assert response.status_code == 400
