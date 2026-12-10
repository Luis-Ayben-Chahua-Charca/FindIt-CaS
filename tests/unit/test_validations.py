from app.models.enums import Category, ObjectState, ReportType
from app.models.schemas import RegisterObject


def test_enum_values():
    assert Category.ELECTRONICO.value == "electronico"
    assert ReportType.PERDIDO.value == "perdido"
    assert ObjectState.FINALIZADO.value == "FINALIZADO"


def test_registration_schema_limits():
    payload = RegisterObject(
        nombre="Billetera",
        categoria=Category.ACCESORIO,
        tipo=ReportType.PERDIDO,
        lugar="Comedor",
        fecha_suceso="2026-12-09",
    )
    assert payload.nombre == "Billetera"
