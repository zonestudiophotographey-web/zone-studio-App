# Zone Studio API

Python API shared by the Zone Studio Android and iOS applications. Both mobile clients use this single backend.

## Stack

- FastAPI for HTTP APIs
- PostgreSQL for persistent data
- SQLAlchemy 2.x with psycopg 3
- Alembic for database migrations
- Argon2 password hashing and JWT bearer access tokens

## Local setup

From the repository root:

```bash
cd backend
python -m venv .venv
# Windows PowerShell: .venv\\Scripts\\Activate.ps1
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
copy .env.example .env  # Windows; on macOS/Linux use: cp .env.example .env
# Edit .env: set DATABASE_URL and generate a private JWT_SECRET_KEY of at least 32 characters.
alembic upgrade head
uvicorn app.main:app --reload
```

API docs: http://127.0.0.1:8000/docs

## Authentication endpoints

- `POST /auth/register` — creates a client account. Public registration cannot assign the admin role.
- `POST /auth/login` — verifies credentials and returns a short-lived JWT bearer token.
- `GET /auth/me` — returns the authenticated user's profile; requires `Authorization: Bearer <token>`.
- `GET /admin/access-check` — example administrator-only route; requires an admin token.

Registration accepts JSON with `display_name`, `email`, and a password of at least 12 characters. Login accepts `email` and `password`.

## Database migrations

Run `alembic upgrade head` after configuring `DATABASE_URL`. To create future migrations after changing models:

```bash
alembic revision --autogenerate -m "describe the change"
alembic upgrade head
```

## Deployment

Set the service root directory to `backend`, install with `pip install -r requirements.txt`, and start with:

```bash
alembic upgrade head && uvicorn app.main:app --host 0.0.0.0 --port $PORT
```

Set `DATABASE_URL`, `JWT_SECRET_KEY`, `ACCESS_TOKEN_EXPIRE_MINUTES`, and `CORS_ORIGINS` as hosting environment variables. Generate a unique random JWT secret of at least 32 characters. Never commit `.env` or production credentials.

## Security notes

- Passwords are stored as Argon2 hashes, never plaintext.
- New public registrations always receive the `client` role.
- Admin permissions are checked on the server for protected endpoints.
- JWTs expire; production deployments must use HTTPS and rate-limit login/registration endpoints.
- An administrator account must be provisioned through a controlled, private process; public registration cannot create admins.

## Current scope

This is the first authentication foundation. Password reset, email verification, refresh-token rotation, audit logging, and admin provisioning will be implemented as separate workflows before production launch. No existing website repository or deployment is modified.
