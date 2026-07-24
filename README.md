# Web API Starter

A minimal, **runnable** FastAPI skeleton with a clean layered architecture. Copy it at the
start of a Web API interview (or a new service) and drop your real domain into the same
slots — routes stay thin, business logic lives in the service, storage hides behind a
repository.

```
app/
  main.py              # create_app() factory + app singleton, wiring on app.state
  api/
    routes.py          # thin endpoints: parse -> call service -> serialize
    dependencies.py    # pull the service off app.state
    errors.py          # consistent { "error": {...} } envelope
  domain/
    models.py          # Item (frozen dataclass) — replace with your entity
    exceptions.py      # DomainError base + NotFound
  schemas/
    items.py           # Pydantic request/response models (separate from domain)
  repositories/
    in_memory.py       # thread-safe dict store; swap for a DB repo in prod
  services/
    item_service.py    # use-case logic
tests/                 # health + items CRUD, runs under pytest
```

## Quick start

```bash
make install     # uv venv (py3.12) + install package and dev deps
make test        # run the test suite
make run         # start uvicorn at http://127.0.0.1:8000  (docs at /docs)
```

Without `uv`:

```bash
python3.12 -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
pytest -q
uvicorn app.main:app --reload
```

## Endpoints

| Method | Path           | Description        |
|--------|----------------|--------------------|
| GET    | `/health`      | liveness check     |
| POST   | `/items`       | create an item     |
| GET    | `/items`       | list items         |
| GET    | `/items/{id}`  | get one item (404 if missing) |

```bash
curl -s localhost:8000/health
curl -s -X POST localhost:8000/items -H 'Content-Type: application/json' -d '{"name":"widget"}'
curl -s localhost:8000/items
```

Errors use one envelope:

```json
{ "error": { "code": "NOT_FOUND", "message": "Item not found", "details": {"id": "..."} } }
```

## How to extend

To add a resource `X`: create `domain/models.py::X`, a `repositories` store, an
`services/x_service.py`, `schemas/x.py`, and routes in `api/routes.py`; wire the service
onto `app.state` in `create_app()`. Each layer has one job, so the pattern grows without
`main.py` turning into a junk drawer.
