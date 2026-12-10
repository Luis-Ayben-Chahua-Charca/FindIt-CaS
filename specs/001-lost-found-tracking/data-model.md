# Data Model

## Objeto reportado

Representa un objeto perdido o encontrado.

| Field | Type | Required | Validation |
|---|---|---|---|
| id | integer/UUID | yes | Unique, immutable |
| nombre | string | yes | 1-150 characters |
| categoria | enum | yes | electronico, documento, ropa, accesorio, otro |
| tipo | enum | yes | perdido, encontrado |
| lugar | string | yes | 1-200 characters |
| fecha_suceso | date | yes | Valid date |
| fecha_registro | datetime | yes | Generated on creation |
| descripcion | text | no | Color, marca y rasgos cuando se proporcionen |
| estado | enum | yes | PERDIDO, ENCONTRADO, FINALIZADO |
| motivo_final | enum | no | DEVUELTO, RECLAMADO |

## Historial de estado

Registra una transición de forma append-only.

| Field | Type | Required | Validation |
|---|---|---|---|
| id | integer/UUID | yes | Unique |
| objeto_id | FK | yes | References existing object |
| estado_anterior | enum | yes | Valid state |
| estado_nuevo | enum | yes | Valid state |
| fecha_cambio | datetime | yes | Generated at change |
| motivo_final | enum | no | Required for FINALIZADO |

## Relationships

- One `ObjetoReportado` has many `HistorialEstado` entries.
- Deleting an object is out of scope; no delete operation is exposed.

## State transitions

- `PERDIDO -> ENCONTRADO`
- `ENCONTRADO -> FINALIZADO`
- No transitions from `FINALIZADO`
- `motivo_final` must be `DEVUELTO` or `RECLAMADO`

The finalization reason `DEVUELTO` or `RECLAMADO` is an attribute of the event and does not
create separate final states.
