# Backend

FastAPI + SQLAlchemy + PostgreSQL. The setup is done; the entities, services
and controllers are yours to write.

## Run it

You need Python 3.10+ and Docker (or your own PostgreSQL).
Run everything from the `backend` folder.

```bash
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
docker compose up -d             # starts the database
uvicorn app.main:app --reload
```

- http://localhost:8000/docs lists every endpoint and lets you try it
- http://localhost:8000/health checks the server
- http://localhost:8000/health/db checks the database connection

Not using Docker? Create an empty database and set `DATABASE_URL` in `.env`.

Run the tests with `pytest`.

## Where things go

| Folder | Job |
|---|---|
| `app/entities` | Classes that map to database tables |
| `app/services` | The application's rules and database work |
| `app/controllers` | URLs: read the request, call a service, return the result |
| `migrations/versions` | Generated database changes (commit these) |

A request flows: **controller → service → entity → database**.

## Adding a feature

1. Write the entity and import it in `app/entities/__init__.py`.
2. Generate a migration, **read it**, then apply it:
   ```bash
   alembic revision --autogenerate -m "describe the change"
   alembic upgrade head
   ```
3. Write the service.
4. Write the controller and register it in `app/controllers/__init__.py`.
5. Try it at `/docs`, then write a test in `tests/`.
