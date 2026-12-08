# Feature Specification: Registro y seguimiento de objetos perdidos

**Feature Branch**: `001-lost-found-tracking`

**Created**: 2026-12-08

**Status**: Draft

**Input**: User description: "FindIt es un sistema para registrar objetos perdidos o encontrados dentro de una universidad. Un usuario (estudiante, docente o personal) puede registrar objetos, añadir o editar su descripción, consultar y buscar reportes, y cambiar su estado conservando el historial. El objetivo es reducir el tiempo que tarda un objeto en volver a su dueño y centralizar los reportes."

## Clarifications

### Session 2026-12-08

- Q: ¿Quién debe poder editar la descripción y cambiar el estado de un reporte? → A: Cualquier estudiante, docente o miembro del personal.
- Q: ¿«Devuelto» y «Reclamado» deben representar el mismo estado final o dos estados distintos? → A: Son etiquetas alternativas para un único estado final.
- Q: ¿La comunidad universitaria debe iniciar sesión para usar FindIt? → A: Se requiere inicio de sesión universitario para todas las acciones.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Registrar un objeto (Priority: P1)

Como estudiante, docente o miembro del personal con sesión universitaria iniciada, quiero registrar un objeto perdido o encontrado para centralizar el reporte y facilitar que pueda localizarse.

**Why this priority**: Los reportes son la base del sistema y deben existir antes de que alguien pueda consultar o buscar objetos.

**Independent Test**: Registrar por separado un objeto perdido y uno encontrado, y comprobar que cada uno aparece con sus datos y estado inicial correctos.

**Acceptance Scenarios**:

1. **Given** que una persona de la comunidad universitaria tiene los datos requeridos, **When** registra un objeto perdido con nombre, categoría, lugar y fecha, **Then** el sistema guarda el reporte con estado «Perdido», identificador único y fecha de registro.
2. **Given** que una persona de la comunidad universitaria tiene los datos requeridos, **When** registra un objeto encontrado con nombre, categoría, lugar y fecha, **Then** el sistema guarda el reporte con estado «Encontrado», identificador único y fecha de registro.
3. **Given** que falta un dato requerido o la fecha no es válida, **When** la persona intenta registrar el objeto, **Then** el reporte no se guarda y se muestra un mensaje comprensible en español indicando qué debe corregirse.

---

### User Story 2 - Describir un objeto (Priority: P2)

Como estudiante, docente o miembro del personal con sesión universitaria iniciada, quiero añadir o editar la descripción de un objeto para distinguirlo de objetos similares.

**Why this priority**: Los rasgos distintivos ayudan a reconocer un objeto y mejoran la utilidad de la búsqueda y el detalle.

**Independent Test**: Añadir y después editar el color, la marca y los rasgos distintivos de un reporte; comprobar que el detalle refleja la última descripción.

**Acceptance Scenarios**:

1. **Given** que existe un reporte, **When** un estudiante, docente o miembro del personal con sesión universitaria iniciada añade una descripción con color, marca o rasgos distintivos, **Then** la descripción queda asociada al reporte y aparece en su detalle.
2. **Given** que un reporte ya tiene descripción, **When** una persona la edita, **Then** el detalle muestra la descripción actualizada y no duplica el reporte.

---

### User Story 3 - Consultar y buscar reportes (Priority: P2)

Como persona de la comunidad universitaria con sesión iniciada, quiero consultar el listado y buscar por datos conocidos para encontrar rápidamente reportes relevantes.

**Why this priority**: Encontrar reportes centralizados es el paso necesario para reconocer un objeto y acercarlo a su dueño.

**Independent Test**: Consultar un listado de reportes de prueba, abrir un detalle y repetir búsquedas usando cada criterio disponible.

**Acceptance Scenarios**:

1. **Given** que hay reportes registrados, **When** una persona consulta el listado, **Then** ve los objetos registrados y puede abrir el detalle de cada uno.
2. **Given** que hay reportes que coinciden con un término, categoría, lugar, tipo o estado, **When** la persona busca usando ese criterio, **Then** ve los reportes coincidentes y puede abrir sus detalles.
3. **Given** que la persona combina varios criterios de búsqueda, **When** realiza la búsqueda, **Then** solo se muestran reportes que coinciden con todos los criterios seleccionados.
4. **Given** que ningún reporte coincide con la búsqueda, **When** se muestran los resultados, **Then** se informa claramente que no se encontraron objetos.

---

### User Story 4 - Actualizar el estado del objeto (Priority: P1)

Como estudiante, docente o miembro del personal con sesión universitaria iniciada que consulta un reporte, quiero actualizar el estado de un objeto cuando se encuentra o se devuelve/reclama para que el listado refleje su situación y los cambios sean trazables.

**Why this priority**: Mantener el estado actualizado evita que los reportes parezcan pendientes después de que el objeto fue localizado o devuelto.

**Independent Test**: Cambiar un reporte perdido a encontrado y luego a devuelto; verificar los estados actuales y cada cambio en el historial.

**Acceptance Scenarios**:

1. **Given** que un reporte tiene estado «Perdido», **When** un estudiante, docente o miembro del personal lo actualiza a «Encontrado», **Then** el nuevo estado se muestra y el historial registra ambos estados y la fecha del cambio.
2. **Given** que un reporte tiene estado «Encontrado», **When** una persona lo actualiza a «Devuelto» o «Reclamado», **Then** el nuevo estado se muestra y el historial conserva el cambio.
3. **Given** que el cambio solicitado no está permitido o el reporte no existe, **When** la persona intenta actualizarlo, **Then** el estado no cambia y se muestra un mensaje comprensible en español.

### Edge Cases

- Si dos reportes describen objetos aparentemente iguales, ambos se conservan como reportes separados y reciben identificadores únicos.
- Si un reporte no tiene descripción detallada, se puede consultar el resto de sus datos sin mostrar una descripción inventada.
- Si una búsqueda no incluye criterios o no encuentra coincidencias, el listado y el mensaje de resultados vacíos se presentan sin error.
- Si se intenta cambiar un reporte que ya está en estado final («Devuelto» o «Reclamado»), no se permite otro cambio de estado.
- Si una persona sin sesión universitaria iniciada intenta registrar, consultar, buscar, describir o cambiar el estado, la acción no se realiza y se indica en español que debe iniciar sesión.
- Los datos de contacto de quien reporta no se solicitan ni se muestran en esta funcionalidad.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: El sistema MUST permitir a estudiantes, docentes y personal registrar un objeto como perdido o encontrado.
- **FR-002**: Cada reporte MUST incluir nombre, categoría, lugar y fecha en que el objeto se perdió o encontró. La categoría MUST ser una de estas: electrónico, documento, ropa, accesorio u otro.
- **FR-003**: El sistema MUST asignar a cada reporte un identificador único y registrar la fecha de creación del reporte.
- **FR-004**: El sistema MUST asignar el estado inicial «Perdido» a un reporte de objeto perdido y «Encontrado» a un reporte de objeto encontrado.
- **FR-005**: El sistema MUST permitir a cualquier estudiante, docente o miembro del personal añadir y editar la descripción de un reporte, incluyendo color, marca y rasgos distintivos cuando se conozcan.
- **FR-006**: El sistema MUST permitir consultar un listado de reportes y ver el detalle de cada reporte.
- **FR-007**: El sistema MUST permitir buscar reportes por palabra clave, categoría, lugar, tipo (perdido o encontrado) y estado.
- **FR-008**: Cuando se usan varios criterios de búsqueda, el sistema MUST devolver únicamente los reportes que coinciden con todos los criterios indicados. La palabra clave MUST buscar en el nombre y la descripción.
- **FR-009**: El sistema MUST permitir a cualquier estudiante, docente o miembro del personal realizar las transiciones «Perdido» → «Encontrado» → «Devuelto» o «Reclamado». Un reporte que se registra como encontrado puede pasar directamente a «Devuelto» o «Reclamado». Los estados «Devuelto» y «Reclamado» son finales.
- **FR-010**: Cada cambio de estado MUST conservar en el historial el estado anterior, el estado nuevo y la fecha del cambio.
- **FR-011**: El sistema MUST rechazar reportes incompletos, fechas inválidas y cambios de estado no permitidos, e informar el error en español con instrucciones comprensibles.
- **FR-012**: Esta funcionalidad MUST evitar solicitar o exponer datos de contacto de quien reporta un objeto.
- **FR-013**: El sistema MUST exigir una sesión iniciada con una cuenta universitaria para registrar, consultar, buscar, añadir o editar descripciones y cambiar estados.

### Key Entities *(include if feature involves data)*

- **Reporte de objeto**: Un objeto perdido o encontrado dentro de la universidad; incluye identificador, tipo, nombre, categoría, lugar, fecha del suceso, fecha de registro, descripción y estado actual.
- **Historial de estado**: Registro de cada transición de estado de un reporte; incluye estado anterior, estado nuevo y fecha del cambio, y pertenece a un reporte de objeto.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: En una prueba con usuarios sin capacitación previa, al menos el 90% completa el registro de un reporte válido en menos de 2 minutos.
- **SC-002**: En pruebas de búsqueda con datos conocidos, al menos el 95% de las personas encuentra el reporte esperado en menos de 1 minuto usando uno o más criterios.
- **SC-003**: El 100% de los cambios de estado permitidos realizados durante las pruebas aparece en el historial con estados anterior y nuevo y fecha del cambio.
- **SC-004**: Al menos el 90% de las personas participantes puede consultar el detalle del reporte correcto en menos de 1 minuto desde el listado o los resultados de búsqueda.

## Assumptions

- Todos los estudiantes, docentes y miembros del personal con sesión universitaria iniciada pueden registrar, consultar, buscar, describir y cambiar el estado de reportes; no hay permisos diferenciados entre esos grupos.
- Se dispone de un mecanismo de inicio de sesión con cuenta universitaria; la especificación no elige proveedor ni método de autenticación.
- La fecha indicada por quien reporta corresponde al día en que perdió o encontró el objeto. El sistema también registra por separado la fecha en que se creó el reporte.
- Una descripción detallada es opcional al crear un reporte y puede añadirse o editarse después.
- Las búsquedas pueden combinar criterios; cuando se combinan, todos deben coincidir. La palabra clave se compara con el nombre y la descripción.
- «Devuelto» y «Reclamado» son etiquetas alternativas para los dos posibles estados finales; ambos impiden transiciones posteriores.
- No se recopilan datos de contacto de quien reporta como parte de esta funcionalidad. La inclusión de dichos datos requeriría una especificación adicional que defina el acceso autorizado.
