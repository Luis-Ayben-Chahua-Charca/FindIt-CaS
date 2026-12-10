# Tasks: Registro y seguimiento de objetos perdidos

**Input**: Design documents from `/specs/001-lost-found-tracking/`

**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/openapi.yaml

**Tests**: The constitution requires acceptance tests for every user story. Tasks include pytest contract,
service, integration and acceptance coverage.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to
- Exact file paths are included in every implementation task

## Phase 1: Setup (Shared Infrastructure)

- [X] T001 Create the application and test package structure in app/, app/models/, app/services/,
  app/routers/, app/static/, tests/unit/, tests/integration/, and tests/acceptance/
- [X] T002 Initialize Python dependencies in requirements.txt with FastAPI, Uvicorn, SQLAlchemy,
  Pydantic, pytest and HTTPX
- [X] T003 [P] Configure pytest and isolated SQLite test settings in pytest.ini and
  tests/conftest.py
- [X] T004 [P] Create the Spanish application configuration and startup entry point in app/config.py
  and app/main.py

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before any user story can be implemented

- [X] T005 Create SQLAlchemy session, engine and declarative base in app/models/database.py
- [X] T006 [P] Create the database initialization and table creation helper in app/models/database.py
- [X] T007 [P] Implement the minimal university-session dependency in app/services/auth_service.py
- [X] T008 [P] Implement the shared Spanish API error response format in app/routers/errors.py
- [X] T009 [P] Create shared Pydantic API schemas for validation errors and object payloads in
  app/models/schemas.py
- [X] T010 Create both core SQLAlchemy entities in app/models/object_report.py using the canonical
  constraints for `ObjetoReportado.id`, `ObjetoReportado.nombre`, `ObjetoReportado.categoria`, `ObjetoReportado.tipo`,
  `ObjetoReportado.lugar`, `ObjetoReportado.fecha_suceso`, `ObjetoReportado.fecha_registro`,
  `ObjetoReportado.descripcion`, `ObjetoReportado.estado`, `ObjetoReportado.motivo_final`,
  `HistorialEstado.id`, `HistorialEstado.estado_anterior`, `HistorialEstado.estado_nuevo`,
  `HistorialEstado.fecha_cambio`, `HistorialEstado.motivo_final` and
  `HistorialEstado.objeto_id` from data-model.md
- [X] T011 Implement allowed categories and states as shared enums in app/models/enums.py
- [X] T012 [P] Register API routers and static HTML/CSS/JavaScript hosting in app/main.py

**Checkpoint**: Foundation ready - all user stories can now start

## Phase 3: User Story 1 - Registrar un objeto (Priority: P1) 🎯 MVP

**Goal**: Allow a signed-in community member to register lost or found objects with validated
base fields and initial state.

**Independent Test**: A pytest acceptance test registers lost and found objects and verifies
unique identifiers, dates and initial states.

### Tests for User Story 1

- [X] T013 [P] [US1] Write contract tests for POST /api/objetos and 400/401 responses in
  tests/acceptance/test_register_object.py based on contracts/openapi.yaml
- [X] T014 [P] [US1] Write integration tests for valid lost/found registration and invalid required
  fields in tests/integration/test_register_object.py

### Implementation for User Story 1

- [X] T015 [P] [US1] Add Pydantic registration fields and enum constraints in app/models/schemas.py
  with canonical citations for `ObjetoReportado.nombre`, `ObjetoReportado.categoria`,
  `ObjetoReportado.tipo`, `ObjetoReportado.lugar`, `ObjetoReportado.fecha_suceso`,
  `ObjetoReportado.descripcion` and `ObjetoReportado.estado` from data-model.md
- [X] T016 [US1] Implement register-object validation and persistence in app/services/object_service.py
  using `ObjetoReportado.id`, `ObjetoReportado.fecha_registro` and initial state rules from
  data-model.md
- [X] T017 [US1] Implement POST /api/objetos in app/routers/objects.py with Spanish validation,
  session enforcement and 201/400/401 responses
- [X] T018 [US1] Add the registration form and API call in app/static/index.html and app/static/app.js

**Checkpoint**: User Story 1 is independently functional and testable

## Phase 4: User Story 2 - Describir un objeto (Priority: P2)

**Goal**: Allow a signed-in community member to add or edit the distinguishing description of a report.

**Independent Test**: A pytest acceptance test adds and updates a description and verifies the
object detail reflects only the latest value.

### Tests for User Story 2

- [X] T019 [P] [US2] Write contract tests for PATCH /api/objetos/{objeto_id} and Spanish errors in
  tests/acceptance/test_describe_object.py based on contracts/openapi.yaml
- [X] T020 [P] [US2] Write integration tests for adding and replacing descriptions in
  tests/integration/test_describe_object.py

### Implementation for User Story 2

- [X] T021 [P] [US2] Add description update validation in app/models/schemas.py citing
  `ObjetoReportado.descripcion` from data-model.md
- [X] T022 [US2] Implement add/edit-description behavior in app/services/object_service.py while
  preserving canonical `ObjetoReportado.descripcion` constraints
- [X] T023 [US2] Implement PATCH /api/objetos/{objeto_id} in app/routers/objects.py with 200/400/401/404
  responses
- [X] T024 [US2] Add description editing controls to app/static/index.html and app/static/app.js

**Checkpoint**: User Stories 1 and 2 work independently

## Phase 5: User Story 3 - Consultar y buscar reportes (Priority: P2)

**Goal**: Allow signed-in members to list objects, open details and combine search filters.

**Independent Test**: A pytest acceptance test checks listing, detail, combined filters and empty
results with no implementation errors.

### Tests for User Story 3

- [X] T025 [P] [US3] Write contract tests for GET /api/objetos and GET /api/objetos/{objeto_id} in
  tests/acceptance/test_search_object.py based on contracts/openapi.yaml
- [X] T026 [P] [US3] Write integration tests for keyword/category/location/type/state combinations and
  empty results in tests/integration/test_search_object.py

### Implementation for User Story 3

- [X] T027 [P] [US3] Implement query filters in app/services/object_service.py for
  `ObjetoReportado.nombre`, `ObjetoReportado.descripcion`, `ObjetoReportado.categoria`,
  `ObjetoReportado.lugar`, `ObjetoReportado.tipo` and `ObjetoReportado.estado` using
  data-model.md citations
- [X] T028 [US3] Implement GET /api/objetos and GET /api/objetos/{objeto_id} in app/routers/objects.py
  with session enforcement and 200/401/404 responses
- [X] T029 [US3] Add listing, detail and combined-search UI in app/static/index.html and app/static/app.js
- [X] T030 [US3] Add empty-results and API error presentation in Spanish in app/static/app.js

**Checkpoint**: Search and consultation work independently alongside US1 and US2

## Phase 6: User Story 4 - Actualizar el estado (Priority: P1)

**Goal**: Allow signed-in members to progress a report through valid states and retain append-only
state history.

**Independent Test**: A pytest acceptance test performs the `PERDIDO -> ENCONTRADO -> FINALIZADO`
flow and rejects transitions from the final state.

### Tests for User Story 4

- [X] T031 [P] [US4] Write contract tests for PATCH /api/objetos/{objeto_id}/estado and invalid/final
  transitions in tests/acceptance/test_change_state.py based on contracts/openapi.yaml
- [X] T032 [P] [US4] Write integration tests for successful transitions and history append behavior in
  tests/integration/test_change_state.py

### Implementation for User Story 4

- [X] T033 [P] [US4] Implement state-transition validation in app/services/state_service.py using
  `ObjetoReportado.estado`, `HistorialEstado.estado_anterior`,
  `HistorialEstado.estado_nuevo`, `HistorialEstado.fecha_cambio`,
  `HistorialEstado.motivo_final` and `HistorialEstado.objeto_id` from data-model.md
- [X] T034 [US4] Implement append-only history persistence in app/models/object_report.py for
  `HistorialEstado.objeto_id`, `HistorialEstado.estado_anterior`,
  `HistorialEstado.estado_nuevo`, `HistorialEstado.fecha_cambio` and
  `HistorialEstado.motivo_final`
- [X] T035 [US4] Implement PATCH /api/objetos/{objeto_id}/estado in app/routers/objects.py with
  200/400/401/404 responses and Spanish errors
- [X] T036 [US4] Add state-change controls and history display in app/static/index.html and app/static/app.js

**Checkpoint**: All user stories have independently passing acceptance coverage

## Phase 7: Polish & Cross-Cutting Concerns

- [X] T037 [P] Add responsive Spanish styles in app/static/styles.css
- [X] T038 [P] Add unit tests for enum, date and field validation in tests/unit/test_validations.py
- [X] T039 Add privacy verification ensuring no contact fields appear in models or API responses
- [X] T040 Run the complete pytest suite and fix acceptance, integration and unit failures
- [X] T041 Run the quickstart.md validation scenarios and verify Spanish user-facing errors
- [X] T042 Update README.md with setup and run instructions
- [X] T043 Escape user-provided text (nombre, lugar, descripcion, historial) before inserting it into the DOM in app/static/app.js, avoiding innerHTML with unescaped data
- [X] T044 [US4] Prevent PERDIDO → FINALIZADO transitions in app/services/state_service.py and
  app/static/app.js, and verify the 400 response in tests/integration/test_change_state.py

## Dependencies & Execution Order

### Phase Dependencies

- Setup (Phase 1) has no dependencies
- Foundational (Phase 2) depends on Setup and blocks all user stories
- User Story phases depend on Foundational; US1 and US4 are P1, US2 and US3 are P2
- Polish depends on all required user stories

### User Story Dependencies

- US1: Independent after Foundational
- US2: Independent; integrates with the Object report model
- US3: Independent; uses Object report fields and no separate story state
- US4: Independent; uses Object report and History entities

### Within Each User Story

- Acceptance and integration tests are written before implementation
- Models and shared schemas precede services
- Services precede routes
- Core implementation precedes frontend integration

## Parallel Execution Examples

### User Story 1

- T013 acceptance contract tests and T014 integration tests can run together
- T015 schema work and T018 frontend registration work can run after T005-T011 foundations

### User Story 2

- T019 acceptance tests, T020 integration tests and T021 schema validation can run in parallel

### User Story 3

- T025 acceptance tests and T026 integration tests can run together
- T029 and T030 frontend tasks can run in parallel after T028 is designed

### User Story 4

- T031 acceptance tests and T032 integration tests can run together
- T033 transition service and T034 history persistence can run independently before T035

## Implementation Strategy

### MVP First

1. Complete Setup and Foundational phases
2. Complete US1 registration
3. Stop and validate US1 independently
4. Add US4 state transitions as the second P1 increment
5. Add US2 description and US3 search/list

### Incremental Delivery

1. Foundation
2. US1
3. US4
4. US2
5. US3
6. Polish and cross-cutting validation

### Parallel Team Strategy

After Foundation, separate developers can work on US1, US2, US3 and US4, with shared model
changes reviewed centrally to avoid conflicts.

## Notes

- [P] tasks are in different files or have no dependency on incomplete tasks
- [US*] labels appear only in user-story phases
- Every model field constraint is tied to data-model.md in the relevant implementing task
- Commit after each task or logical group
