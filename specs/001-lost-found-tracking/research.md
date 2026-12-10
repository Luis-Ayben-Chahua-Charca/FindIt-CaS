# Phase 0: Research

## Decision: Arquitectura monolítica por capas

**Rationale:** FastAPI puede servir el frontend y exponer rutas REST desde el mismo proceso.
La separación entre modelos, servicios y rutas mantiene el dominio comprobable sin introducir
microservicios ni despliegues innecesarios.

**Alternatives considered:** Backend y frontend separados (rechazado por complejidad adicional);
uso directo de SQLite desde rutas (rechazado por duplicar validaciones y transiciones).

## Decision: SQLAlchemy con SQLite

**Rationale:** SQLite satisface el volumen inicial y permite ejecutar pruebas en una base aislada.
SQLAlchemy centraliza relaciones, validaciones persistentes y acceso transaccional.

**Alternatives considered:** PostgreSQL (válido para escala futura, pero innecesario en esta versión);
almacenamiento en archivos (no garantiza integridad ni consultas estructuradas).

## Decision: Autenticación mínima

**Rationale:** La especificación requiere inicio de sesión universitario, pero esta versión excluye
flujos complejos. Se utilizará una identidad ya provista por el entorno universitario mediante una
sesión mínima o cabecera equivalente no desarrollada como proveedor nuevo. Todos los miembros
tienen las mismas capacidades y no se modelarán roles.

**Alternatives considered:** OAuth/SSO completo (rechazado por exceder la autenticación simple);
sin autenticación (rechazado por contradecir explícitamente FR-013).

## Decision: Estados normalizados

**Rationale:** Los estados válidos serán `PERDIDO`, `ENCONTRADO`, `FINALIZADO`. Las etiquetas
«Devuelto» y «Reclamado» se representan como el motivo final del mismo estado final. Esta decisión
resuelve la ambigüedad aclarada y evita estados redundantes.

**Alternatives considered:** Dos estados finales separados `DEVUELTO` y `RECLAMADO` (rechazado
por la aclaración A del usuario).

## Decision: API REST y respuestas en español

**Rationale:** FastAPI y Pydantic permiten validar entradas y responder con mensajes estables.
Los errores de usuario se presentarán en español y los errores internos no expondrán detalles.

**Alternatives considered:** GraphQL y RPC (rechazados por no aportar valor al alcance solicitado).

## Decision: Pruebas

**Rationale:** pytest cubrirá servicios y rutas con base SQLite temporal. Las pruebas de aceptación
validarán cada historia en HTTP, incluyendo errores y estado final.

**Alternatives considered:** Pruebas solo de interfaz (rechazadas por no validar integridad y API);
pruebas manuales (rechazadas por incumplir la constitución).
