from enum import Enum


class Category(str, Enum):
    ELECTRONICO = "electronico"
    DOCUMENTO = "documento"
    ROPA = "ropa"
    ACCESORIO = "accesorio"
    OTRO = "otro"


class ReportType(str, Enum):
    PERDIDO = "perdido"
    ENCONTRADO = "encontrado"


class ObjectState(str, Enum):
    PERDIDO = "PERDIDO"
    ENCONTRADO = "ENCONTRADO"
    FINALIZADO = "FINALIZADO"


class FinalReason(str, Enum):
    DEVUELTO = "DEVUELTO"
    RECLAMADO = "RECLAMADO"
