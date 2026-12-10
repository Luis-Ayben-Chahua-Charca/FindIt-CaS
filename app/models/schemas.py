from datetime import date

from pydantic import BaseModel, Field

from app.models.enums import Category, FinalReason, ObjectState, ReportType


class RegisterObject(BaseModel):
    nombre: str = Field(min_length=1, max_length=150)
    categoria: Category
    tipo: ReportType
    lugar: str = Field(min_length=1, max_length=200)
    fecha_suceso: date
    descripcion: str | None = Field(default=None, max_length=5000)


class UpdateDescription(BaseModel):
    descripcion: str = Field(min_length=1, max_length=5000)


class ChangeState(BaseModel):
    estado: ObjectState
    motivo_final: FinalReason | None = None
