# Sakan Gardenz – Website + API

Bilingual (Arabic / English) website for Sakan Gardenz Real Estate Development and its first project, Sakan Gardenz Tower (Tanta · New Garden), with a FastAPI backend ready for future features.

Live: https://sakan-gardenz.vercel.app

## Structure

```
public/            static site (served as-is by Vercel)
  index.html
  assets/
backend/           FastAPI app
  main.py          app factory, all routes under /api
  config.py        settings from environment variables
  schemas.py       Pydantic models
  routers/         one file per feature (health.py, leads.py)
  local.py         local dev: API + site on one server
api/index.py       Vercel entry point (imports backend.main:app)
tests/             pytest
vercel.json        serves public/, routes /api/* to FastAPI
```

## Run locally

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements-dev.txt
uvicorn backend.local:app --reload
```

- Site: http://localhost:8000
- API docs: http://localhost:8000/api/docs

Tests: `pytest`

## API

| Method | Path          | What it does |
|--------|---------------|--------------|
| GET    | /api/health   | Status check |
| POST   | /api/leads    | Validates an interest form (name, Egyptian mobile, unit, payment, time, lang), logs it, returns a ready WhatsApp link. Not wired to the site yet. |
| GET    | /api/docs     | Swagger UI (local and preview only, hidden in production) |

## Adding a feature

1. Create `backend/routers/<feature>.py` with an `APIRouter`.
2. Include it in `backend/main.py` (`api.include_router(...)`).
3. Add a test in `tests/`, push to a branch, check the Vercel preview, then merge to `main`.

## Environment variables (Vercel → Settings → Environment Variables)

| Name             | Default        | Use |
|------------------|----------------|-----|
| SALES_WHATSAPP   | 201289449407   | Number used in lead WhatsApp links |
| CORS_ORIGINS     | (empty)        | Extra origins allowed to call the API, comma separated |

Pushing to `main` deploys to production automatically.
