from datetime import datetime, timezone

from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.enums import FinalReason, ObjectState
from app.models.object_report import ObjectReport, StateHistory


def change_state(
    db: Session,
    item: ObjectReport,
    estado_nuevo: ObjectState,
    motivo_final: FinalReason | None,
) -> ObjectReport:
    previous = item.estado

    allowed = (
        (previous == ObjectState.PERDIDO and estado_nuevo == ObjectState.ENCONTRADO)
        or (previous == ObjectState.PERDIDO and estado_nuevo == ObjectState.FINALIZADO)
        or (previous == ObjectState.ENCONTRADO and estado_nuevo == ObjectState.FINALIZADO)
    )
    if not allowed:
        raise HTTPException(
            status_code=400,
            detail="Esta transición de estado no está permitida.",
        )
    if estado_nuevo == ObjectState.FINALIZADO and motivo_final is None:
        raise HTTPException(
            status_code=400,
            detail="Debe indicar si el objeto fue devuelto o reclamado.",
        )

    item.estado = estado_nuevo
    item.motivo_final = motivo_final
    db.add(
        StateHistory(
            objeto_id=item.id,
            estado_anterior=previous,
            estado_nuevo=estado_nuevo,
            fecha_cambio=datetime.now(timezone.utc),
            motivo_final=motivo_final,
        )
    )
    db.commit()
    db.refresh(item)
    return item
