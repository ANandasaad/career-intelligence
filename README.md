# Career Intelligence

## PostgreSQL Setup

1. Install PostgreSQL locally or use a hosted PostgreSQL service.
2. Create a database, for example:

```bash
createdb career_intelligence
```

3. Copy `.env.example` to `.env` and update the connection string:

```bash
cp .env.example .env
```
```
DATABASE_URL=postgresql://postgres:password@localhost:5432/career_intelligence
```

4. Start the FastAPI app:

```bash
uvicorn main:app --reload
```

## Database Connection

This project uses `asyncpg` for PostgreSQL connections and loads settings from `.env` via `pydantic`.

- `config.py` defines the database settings.
- `database.py` creates an async connection pool and provides helpers.
- `main.py` opens the pool on startup and closes it on shutdown.

## Creating the Resume Table

You can create the `resumes` table using the helper in `database.py`.

```python
import asyncio
from database import database, create_resume_table

async def init():
    await database.connect()
    await create_resume_table()
    await database.disconnect()

asyncio.run(init())
```

