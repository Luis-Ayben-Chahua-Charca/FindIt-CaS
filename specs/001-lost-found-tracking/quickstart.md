# Quickstart

## Prerequisites

- Python 3.11 or newer
- `pip`
- A university session mechanism available to the application

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install fastapi sqlalchemy pydantic pytest httpx
```

## Run

```bash
uvicorn app.main:app --reload
```

Open `http://127.0.0.1:8000`.

## Validation scenarios

1. Sign in with a university account.
2. Register a lost object with name, category, location and date.
3. Verify that the object receives a unique identifier, `PERDIDO` state and registration date.
4. Add color, brand and distinguishing characteristics.
5. Search by keyword and category; verify combined filters require both matches.
6. Change the state from `PERDIDO` to `ENCONTRADO`.
7. Finalize it as `DEVUELTO` or `RECLAMADO`.
8. Open the detail and verify both changes appear in the status history.
9. Attempt an invalid transition and verify that the Spanish error does not change the state.
10. Attempt an operation without a university session and verify the authentication error.

## Tests

```bash
pytest
```

Acceptance tests must cover all user stories and must fail when required validation or history
entries are missing. API behavior is documented in [contracts/openapi.yaml](contracts/openapi.yaml);
the database entities and transitions are documented in [data-model.md](data-model.md).
