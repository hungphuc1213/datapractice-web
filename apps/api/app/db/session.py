# apps/api/app/db/session.py
"""Async engine + session per request. The engine lives on app.state (created in the lifespan)."""

from __future__ import annotations

from collections.abc import AsyncIterator

from fastapi import Request
from sqlalchemy.ext.asyncio import AsyncEngine, AsyncSession, async_sessionmaker, create_async_engine
from sqlalchemy.pool import NullPool

from app.core.config import async_database_url


def make_engine(database_url: str, null_pool: bool = False) -> AsyncEngine:
    if null_pool:  # tests: several TestClients (each with its own event loop) share one app
        return create_async_engine(async_database_url(database_url), poolclass=NullPool)
    return create_async_engine(async_database_url(database_url), pool_pre_ping=True, pool_size=5, max_overflow=5)


def make_sessionmaker(engine: AsyncEngine) -> async_sessionmaker[AsyncSession]:
    return async_sessionmaker(engine, expire_on_commit=False)


async def get_session(request: Request) -> AsyncIterator[AsyncSession]:
    sessionmaker: async_sessionmaker[AsyncSession] = request.app.state.sessionmaker
    async with sessionmaker() as session:
        yield session
