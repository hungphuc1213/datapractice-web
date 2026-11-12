# apps/api/app/main.py
"""FastAPI app. Run from apps/api:  uvicorn app.main:app --reload   (docs: http://localhost:8000/docs)"""

from __future__ import annotations

from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import text

from app.api.deps import SessionDep
from app.api.v1 import auth, problems, submissions, topics
from app.core.config import Settings, get_settings
from app.core.errors import install_error_handlers
from app.db.session import make_engine, make_sessionmaker
from app.services.queue import ArqQueue

API_PREFIX = "/api"


def create_app(settings: Settings | None = None) -> FastAPI:
    settings = settings or get_settings()

    @asynccontextmanager
    async def lifespan(app: FastAPI) -> AsyncIterator[None]:
        engine = make_engine(settings.database_url)
        app.state.engine = engine
        app.state.sessionmaker = make_sessionmaker(engine)
        app.state.queue = ArqQueue(settings.redis_url)  # connects lazily on the first submission
        try:
            yield
        finally:
            queue = getattr(app.state, "queue", None)
            if queue is not None and hasattr(queue, "close"):
                await queue.close()
            await engine.dispose()

    app = FastAPI(
        title="Practice Platform API",
        version="0.1.0",
        lifespan=lifespan,
        docs_url="/docs",
        openapi_url=f"{API_PREFIX}/openapi.json",
    )
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins,
        allow_credentials=True,  # the session cookie
        allow_methods=["GET", "POST", "PUT", "PATCH", "DELETE"],
        allow_headers=["Content-Type"],
    )
    install_error_handlers(app)

    @app.get(f"{API_PREFIX}/health", tags=["meta"])
    async def health(session: SessionDep) -> dict[str, str]:
        await session.execute(text("SELECT 1"))
        return {"status": "ok"}

    for router in (auth.router, topics.router, problems.router, submissions.router):
        app.include_router(router, prefix=API_PREFIX)
    return app


app = create_app()
