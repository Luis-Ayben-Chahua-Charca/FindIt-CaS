# FindIt

Sistema universitario web para registrar y seguir objetos perdidos o encontrados.

## Requisitos

- Python 3.11 o posterior

## Ejecución

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Abra `http://127.0.0.1:8000`. Las operaciones requieren el encabezado
`X-University-Session` con una sesión universitaria existente.

## Pruebas

```bash
pytest -q
```
