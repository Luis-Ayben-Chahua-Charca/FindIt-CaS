from datetime import datetime, timezone

from sqlalchemy import or_
from sqlalchemy.orm import Session

from app.models.enums import Category, ObjectState, ReportType
from app.models.object_report import ObjectReport
from app.models.schemas import RegisterObject


def register_object(db: Session, payload: RegisterObject) -> ObjectReport:
    initial_state = (
        ObjectState.PERDIDO
        if payload.tipo == ReportType.PERDIDO
        else ObjectState.ENCONTRADO
    )
    item = ObjectReport(
        nombre=payload.nombre.strip(),
        categoria=payload.categoria,
        tipo=payload.tipo,
        lugar=payload.lugar.strip(),
        fecha_suceso=payload.fecha_suceso,
        fecha_registro=datetime.now(timezone.utc),
        descripcion=payload.descripcion.strip() if payload.descripcion else None,
        estado=initial_state,
    )
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


def update_description(db: Session, item: ObjectReport, descripcion: str) -> ObjectReport:
    item.descripcion = descripcion.strip()
    db.commit()
    db.refresh(item)
    return item


def search_objects(
    db: Session,
    palabra_clave: str | None = None,
    categoria: Category | None = None,
    lugar: str | None = None,
    tipo: ReportType | None = None,
    estado: ObjectState | None = None,
) -> list[ObjectReport]:
    query = db.query(ObjectReport)
    if palabra_clave:
        pattern = f"%{palabra_clave.strip()}%"
        query = query.filter(or_(ObjectReport.nombre.ilike(pattern), ObjectReport.descripcion.ilike(pattern)))
    if categoria:
        query = query.filter(ObjectReport.categoria == categoria)
    if lugar:
        query = query.filter(ObjectReport.lugar.ilike(f"%{lugar.strip()}%"))
    if tipo:
        query = query.filter(ObjectReport.tipo == tipo)
    if estado:
        query = query.filter(ObjectReport.estado == estado)
    return query.order_by(ObjectReport.fecha_registro.desc()).all()
