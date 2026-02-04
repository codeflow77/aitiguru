from typing import Optional

from sqlalchemy.ext.asyncio import (
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)

from api_service.settings import settings
from api_service.repositories import OrdersRepository

DATABASE_URL = (
    f"postgresql+asyncpg://{settings.DB_USERNAME}:"
    f"{settings.DB_PASSWORD}@{settings.DB_HOST}:"
    f"{settings.DB_PORT}/{settings.DB_DB_NAME}"
)

engine = create_async_engine(
    DATABASE_URL,
    echo=False,
)

async_session_factory = async_sessionmaker(
    engine,
    class_=AsyncSession,
    expire_on_commit=False,
)

_orders_repository: Optional[OrdersRepository] = None


async def get_session() -> AsyncSession:
    async with async_session_factory() as session:
        yield session


def set_orders_repository(repo: OrdersRepository) -> None:
    global _orders_repository
    _orders_repository = repo


def get_orders_repository() -> OrdersRepository:
    if _orders_repository is None:
        set_orders_repository(OrdersRepository(async_session_factory))
    return _orders_repository

