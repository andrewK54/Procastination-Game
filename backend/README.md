# Backend

FastAPI + SQLAlchemy + PostgreSQL. The setup and the `User` entity are done;
the other entities, services and routers are yours to write.

## Run it

You need Python 3.10+ and Docker. No Docker? See
[Run it without Docker](#run-it-without-docker).
Run everything from the `backend` folder.

```bash
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
docker compose up -d             # starts the database
alembic upgrade head             # creates the tables
uvicorn app.main:app --reload
```

- http://localhost:8000/docs lists every endpoint and lets you try it
- http://localhost:8000/health checks the server
- http://localhost:8000/health/db checks the database connection

## Run it without Docker

Docker only runs the database, so you can use a PostgreSQL installed on your
computer instead. These steps are for a Mac with [Homebrew](https://brew.sh).

**1. Install Python and PostgreSQL.** Skip `postgresql@17` if you already have
PostgreSQL.

```bash
brew install python@3.13 postgresql@17
```

**2. Start PostgreSQL and create an empty database.** If you have a different
version, change the `17`.

```bash
brew services start postgresql@17
$(brew --prefix postgresql@17)/bin/createdb game
```

**3. Install the project.** Run this from the `backend` folder.

```bash
$(brew --prefix python@3.13)/bin/python3.13 -m venv .venv
source .venv/bin/activate
python --version                 # must be 3.10 or newer
pip install -r requirements.txt
cp .env.example .env
```

**4. Set the database URL.** In `.env`, replace the `DATABASE_URL` line with this
one, using your Mac username (run `whoami` to see it):

```
DATABASE_URL=postgresql+psycopg://YOUR_USERNAME@localhost:5432/game
```

**5. Create the tables and start the server.**

```bash
alembic upgrade head
uvicorn app.main:app --reload
```

Open http://localhost:8000/health/db. If it says `ok`, everything is connected.

On Windows or Linux, install Python and PostgreSQL your usual way and create a
database called `game`. If your database user has a password, the URL is
`postgresql+psycopg://USERNAME:PASSWORD@localhost:5432/game`.

### If something goes wrong

| Problem | Fix |
|---|---|
| `No such file or directory: 'requirements.txt'` | Go to the `backend` folder first |
| `No matching distribution found for fastapi` | Check `python --version`. If it's older than 3.10, delete `.venv` and repeat step 3 |
| `Database unavailable` | Check that PostgreSQL is running, and the username and port in `.env` |
| `database "game" does not exist` | Repeat the `createdb` command in step 2 |

## Tests

Run them with `pytest` from the `backend` folder.

## Where things go

| Folder | Job |
|---|---|
| `app/entities` | Classes that map to database tables |
| `app/services` | The application's rules and database work |
| `app/routers` | URLs: read the request, call a service, return the result |
| `migrations/versions` | Generated database changes (commit these) |

A request flows: **router → service → entity → database**.

## The current user

There is no login yet. `get_current_user()` in `app/auth.py` always returns the
same test user, so routers can already ask who is logged in. It must be replaced
with real login before the app goes online.

- Never accept a user ID in the request body. Take it from `get_current_user()`.
- When loading a user's data, always filter by that user's ID.

## Adding a feature

1. Write the entity and import it in `app/entities/__init__.py`.
2. Generate a migration, **read it**, then apply it:
   ```bash
   alembic revision --autogenerate -m "describe the change"
   alembic upgrade head
   ```
3. Write the service.
4. Write the router and register it in `app/routers/__init__.py`.
5. Try it at `/docs`, then write a test in `tests/`.
