from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine
from sqlmodel import SQLModel
from sqlmodel.ext.asyncio.session import AsyncSession

from api.config import settings

async_engine = create_async_engine(url=settings.url)

async_session = async_sessionmaker(
    bind=async_engine, class_=AsyncSession, expire_on_commit=False
)


# no longer called: kept for reference only, the schema is now managed by Alembic (migrations/)
async def create_database():
    """Creates every table on the metadata. Unused: Alembic owns the schema now."""
    async with async_engine.begin() as conn:
        await conn.run_sync(SQLModel.metadata.create_all)


async def get_session():
    """FastAPI dependency: yields one async session per request and closes it afterwards."""
    async with async_session() as session:
        yield session
