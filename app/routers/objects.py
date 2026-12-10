from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.models.database import get_db
from app.models.enums import Category, ObjectState, ReportType
from app.models.object_report import ObjectReport
from app.models.schemas import ChangeState, RegisterObject, UpdateDescription
from app.services.auth_service import require_university_session
from app.services.object_service import register_object, search_objects, update_description
from app.services.state_service import change_state

router = APIRouter(prefix="/api/objetos", tags=["objetos"])


def serialize(item: ObjectReport) -> dict:
    return {
        "id": item.id,
        "nombre": item.nombre,
        "categoria": item.categoria.value,
        "tipo": item.tipo.value,
        "lugar": item.lugar,
        "fecha_suceso": item.fecha_suceso.isoformat(),
        "fecha_registro": item.fecha_registro.isoformat(),
        "descripcion": item.descripcion,
        "estado": item.estado.value,
        "motivo_final": item.motivo_final.value if item.motivo_final else None,
        "historial": [
            {
                "id": entry.id,
                "estado_anterior": entry.estado_anterior.value,
                "estado_nuevo": entry.estado_nuevo.value,
                "fecha_cambio": entry.fecha_cambio.isoformat(),
                "motivo_final": entry.motivo_final.value if entry.motivo_final else None,
            }
            for entry in item.history
        ],
    }


def get_item(db: Session, objeto_id: str) -> ObjectReport:
    item = db.get(ObjectReport, objeto_id)
    if item is None:
        raise HTTPException(status_code=404, detail="El objeto no fue encontrado.")
    return item


@router.get("")
def list_objects(
    palabra_clave: str | None = None,
    categoria: Category | None = None,
    lugar: str | None = None,
    tipo: ReportType | None = None,
    estado: ObjectState | None = None,
    db: Session = Depends(get_db),
    session: str = Depends(require_university_session),
):
    items = search_objects(db, palabra_clave, categoria, lugar, tipo, estado)
    return [serialize(item) for item in items]


@router.post("", status_code=201)
def create_object(
    payload: RegisterObject,
    db: Session = Depends(get_db),
    session: str = Depends(require_university_session),
):
    return serialize(register_object(db, payload))


@router.get("/{objeto_id}")
def detail_object(
    objeto_id: str,
    db: Session = Depends(get_db),
    session: str = Depends(require_university_session),
):
    return serialize(get_item(db, objeto_id))


@router.patch("/{objeto_id}")
def edit_description(
    objeto_id: str,
    payload: UpdateDescription,
    db: Session = Depends(get_db),
    session: str = Depends(require_university_session),
):
    item = get_item(db, objeto_id)
    return serialize(update_description(db, item, payload.descripcion))


@router.patch("/{objeto_id}/estado")
def update_state(
    objeto_id: str,
    payload: ChangeState,
    db: Session = Depends(get_db),
    session: str = Depends(require_university_session),
):
    item = get_item(db, objeto_id)
    return serialize(change_state(db, item, payload.estado, payload.motivo_final))
