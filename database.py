import asyncpg

from config import settings


class Database:
    pool: asyncpg.Pool | None = None

    async def connect(self) -> None:
        if self.pool is not None:
            return
        self.pool = await asyncpg.create_pool(
            dsn=str(settings.DATABASE_URL),
            min_size=settings.DATABASE_POOL_MIN_SIZE,
            max_size=settings.DATABASE_POOL_MAX_SIZE,
        )

    async def disconnect(self) -> None:
        if self.pool is not None:
            await self.pool.close()
            self.pool = None

    async def fetchrow(self, query: str, *args):
        assert self.pool is not None, "Database pool is not initialized"
        async with self.pool.acquire() as connection:
            return await connection.fetchrow(query, *args)

    async def fetch(self, query: str, *args):
        assert self.pool is not None, "Database pool is not initialized"
        async with self.pool.acquire() as connection:
            return await connection.fetch(query, *args)

    async def execute(self, query: str, *args):
        assert self.pool is not None, "Database pool is not initialized"
        async with self.pool.acquire() as connection:
            return await connection.execute(query, *args)


database = Database()


async def create_resume_table() -> None:
    await database.execute(
        """
        CREATE TABLE IF NOT EXISTS resumes (
            id SERIAL PRIMARY KEY,
            name TEXT,
            email TEXT,
            phone TEXT,
            objective TEXT,
            work_experience JSONB,
            projects JSONB,
            skills JSONB,
            certificates JSONB,
            education JSONB,
            raw_text TEXT,
            created_at TIMESTAMPTZ DEFAULT NOW()
        )
        """
    )
