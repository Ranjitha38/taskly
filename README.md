# Taskly

A deliberately small but complete task manager, built as a **test fixture** for
Lucigent's code-file classification: every category in the closed vocabulary
(`frontend`, `backend`, `unittest`, `infra`, `database`, `misc`) appears at least
once, so a tagging run has something unambiguous to be judged against.

## Layout

| Path | What it is |
|---|---|
| `backend/app/` | FastAPI service — routes, services, models |
| `backend/migrations/` | Alembic schema history |
| `backend/tests/` | pytest suite |
| `frontend/src/` | React SPA (Vite) |
| `frontend/tests/` | Vitest component tests |
| `infra/` | Dockerfile, compose stack, Terraform |
| `.github/workflows/` | CI pipeline |

## Running it

```bash
docker compose -f infra/docker-compose.yml up -d   # postgres
cd backend && pip install -r requirements.txt && uvicorn app.main:app --reload
cd frontend && npm install && npm run dev
```
