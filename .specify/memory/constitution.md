<!--
Sync Impact Report
Version change: sin versión ratificada → 1.0.0 (adopción inicial)
Modified principles: ninguno; se adoptan Simplicidad primero, Especificación antes del código,
Pruebas obligatorias, Integridad de datos, Usabilidad y Privacidad.
Added sections: Alcance funcional; Flujo de desarrollo.
Removed sections: ninguno.
Follow-up TODOs: ninguno.
-->
# FindIt Constitution

## Core Principles

### I. Simplicidad primero
FindIt MUST limitarse a registrar, describir, consultar, buscar y cambiar el estado de objetos
perdidos o encontrados. No se implementarán funciones adicionales fuera de estas capacidades.
Este límite evita complejidad que no responde al propósito del sistema.

### II. Especificación antes del código
Ninguna funcionalidad se implementará sin una especificación, un plan y una lista de tareas
aprobados. Los tres artefactos MUST estar disponibles antes de comenzar la implementación.

### III. Pruebas obligatorias
Cada historia de usuario MUST incluir pruebas de aceptación. Todas sus pruebas de aceptación
MUST pasar antes de considerar terminada esa historia.

### IV. Integridad de datos
Cada objeto MUST tener un identificador único, una fecha de registro y un estado permitido por
la especificación vigente. Cada cambio de estado MUST quedar registrado para conservar su
trazabilidad.

### V. Usabilidad
La interfaz MUST permitir que estudiantes y personal usen las funciones del sistema sin
capacitación previa. Los mensajes de error MUST ser comprensibles y estar en español.

### VI. Privacidad
Los datos de contacto de quien reporta un objeto MUST mostrarse únicamente a las personas
autorizadas a consultarlos. Las especificaciones y pruebas de cada función que exponga esos
datos MUST verificar esta restricción.

## Alcance funcional

Las operaciones disponibles son registrar, describir, consultar, buscar y cambiar el estado de
un objeto. La especificación de cada funcionalidad MUST definir los estados válidos que apliquen
y los cambios de estado permitidos; el historial de cambios MUST conservarse.

## Flujo de desarrollo

Antes de implementar una historia, el equipo MUST aprobar su especificación, plan y tareas.
Cada historia MUST tener pruebas de aceptación ejecutables y MUST permanecer incompleta hasta
que dichas pruebas pasen. Las revisiones de cambios MUST comprobar el cumplimiento de esta
constitución y de las pruebas aplicables.

## Governance

Toda propuesta de cambio a esta constitución MUST documentar el motivo, el contenido afectado,
la nueva versión y la fecha. El cambio MUST aprobarse y registrarse en este archivo antes de
aplicarse como norma del proyecto.

La versión sigue SemVer: MAJOR para cambios incompatibles o eliminación de principios, MINOR
para principios o requisitos nuevos o materialmente ampliados, y PATCH para aclaraciones sin
cambio de significado. La fecha de última enmienda MUST actualizarse con cada cambio aprobado.

El equipo MUST revisar el cumplimiento al aprobar especificaciones, planes, tareas y cambios de
código. Si una propuesta entra en conflicto con esta constitución, MUST resolverse y documentarse
el conflicto antes de aprobar la propuesta.

**Version**: 1.0.0 | **Ratified**: 2026-12-08 | **Last Amended**: 2026-12-08
