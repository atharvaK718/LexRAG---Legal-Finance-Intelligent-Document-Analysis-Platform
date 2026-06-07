from typing import AsyncGenerator

from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine

from config.settings import settings
from config.logging_config import get_logger

logger = get_logger(__name__)

# Create the async SQLAlchemy engine
engine = create_async_engine(
    settings.db.SQLALCHEMY_DATABASE_URI,
    echo=False, # Set to True for debugging SQL queries
    future=True,
    pool_size=20,
    max_overflow=10,
    pool_recycle=3600,
)

# Create session factory
async_session_maker = async_sessionmaker(
    engine, class_=AsyncSession, expire_on_commit=False, autoflush=False
)


async def get_db_session() -> AsyncGenerator[AsyncSession, None]:
    """
    Dependency for getting an async database session.
    Yields a session and automatically closes it when done.
    """
    async with async_session_maker() as session:
        try:
            yield session
        except Exception as e:
            await session.rollback()
            logger.error(f"Database session error: {e}")
            raise
        finally:
            await session.close()
