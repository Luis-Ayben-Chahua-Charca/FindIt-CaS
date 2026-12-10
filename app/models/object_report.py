from datetime import date, datetime
import uuid

from sqlalchemy import Date, DateTime, Enum, ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.database import Base
from app.models.enums import Category, FinalReason, ObjectState, ReportType


class ObjectReport(Base):
    __tablename__ = "object_reports"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    nombre: Mapped[str] = mapped_column(String(150), nullable=False)
    categoria: Mapped[Category] = mapped_column(Enum(Category), nullable=False)
    tipo: Mapped[ReportType] = mapped_column(Enum(ReportType), nullable=False)
    lugar: Mapped[str] = mapped_column(String(200), nullable=False)
    fecha_suceso: Mapped[date] = mapped_column(Date, nullable=False)
    fecha_registro: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)
    descripcion: Mapped[str | None] = mapped_column(Text, nullable=True)
    estado: Mapped[ObjectState] = mapped_column(
        Enum(ObjectState),
        default=ObjectState.PERDIDO,
        nullable=False,
    )
    motivo_final: Mapped[FinalReason | None] = mapped_column(Enum(FinalReason), nullable=True)

    history: Mapped[list["StateHistory"]] = relationship(
        back_populates="object",
        cascade="all",
        order_by="StateHistory.fecha_cambio",
    )


class StateHistory(Base):
    __tablename__ = "state_history"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    objeto_id: Mapped[str] = mapped_column(
        ForeignKey("object_reports.id"),
        nullable=False,
    )
    estado_anterior: Mapped[ObjectState] = mapped_column(Enum(ObjectState), nullable=False)
    estado_nuevo: Mapped[ObjectState] = mapped_column(Enum(ObjectState), nullable=False)
    fecha_cambio: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)
    motivo_final: Mapped[FinalReason | None] = mapped_column(Enum(FinalReason), nullable=True)

    object: Mapped[ObjectReport] = relationship(back_populates="history")
