# Zone Studio API

Python API shared by the Zone Studio Android and iOS applications. Both mobile clients will use this single backend.

## Stack

- FastAPI for HTTP APIs
- PostgreSQL for persistent data
- SQLAlchemy 2.x with psycopg 3 for database access
- Pydantic Settings for environment-based configuration

## Local setup

From the repository root:

```bash
cd backend
python -m venv .venv
# Windows PowerShell: .venv\\Scripts\\Activate.ps1
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
copy .env.example .env  # Windows; on macOS/Linux use: cp .env.example .env
# Edit .env and set DATABASE_URL to your PostgreSQL connection string.
uvicorn app.main:app --reload
```

API docs: http://127.0.0.1:8000/docs

## Health endpoints

- `GET /health` checks that the API process is responding.
- `GET /health/ready` checks that PostgreSQL is configured and reachable.

## Deployment

Set the service root directory to `backend`, install with `pip install -r requirements.txt`, and start with:

```bash
uvicorn app.main:app --host 0.0.0.0 --port $PORT
```

Configure `DATABASE_URL` and `CORS_ORIGINS` as secret/environment settings in the hosting provider. Never commit `.env` or production credentials.

## Current scope

This is the initial backend foundation. Authentication, client/admin roles, bookings, galleries, payments, and upload integrations will be added in separate, tested modules as the requirements are implemented. No existing website repository or deployment has been modified.
