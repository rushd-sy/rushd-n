from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from collections.abc import AsyncGenerator

from config import settings

engine = create_async_engine(
    settings.DATABASE_URL, 
    echo=settings.SQLALCHEMY_ECHO
)

CurrentAsyncSesson = async_sessionmaker(
    bind=engine,
    class_=AsyncSession, 
    expire_on_commit=False,
)

async def get_db() -> AsyncGenerator[AsyncSession, None]:
    async with CurrentAsyncSesson() as session:
        yield session
