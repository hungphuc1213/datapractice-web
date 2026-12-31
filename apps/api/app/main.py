# apps/api/app/main.py
"""FastAPI app. Run from apps/api:  uvicorn app.main:app --reload   (docs: http://localhost:8000/docs)"""

from __future__ import annotations

import asyncio
import logging
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request, Response
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import text

from app.api.deps import SessionDep
from app.api.v1 import (
    analytics,
    certificates,
    activity,
    auth,
    community,
    enrollments,
    insight,
    learning,
    notes,
    notifications,
    payments,
    problems,
    reference,
    submissions,
    topics,
    tutor,
    sanity,
)
from app.core.config import Settings, get_settings
from app.core.errors import install_error_handlers
from app.db.session import make_engine, make_sessionmaker
from app.services.queue import ArqQueue

API_PREFIX = "/api"

# Security headers (decision 2026-12-02). The API only returns JSON: nothing may embed it in a frame
# (clickjacking), browsers must not guess another content type, and a response opened directly in a tab can
# never run a script or load anything (CSP default-src 'none'). The Swagger page /docs needs its CDN assets,
# so it keeps only the anti-framing part.
SECURITY_HEADERS = {
    "X-Frame-Options": "DENY",
    "X-Content-Type-Options": "nosniff",
    "Referrer-Policy": "strict-origin-when-cross-origin",
}
API_CSP = "default-src 'none'; frame-ancestors 'none'; base-uri 'none'; form-action 'none'"
DOCS_CSP = "frame-ancestors 'none'"


async def _premium_job(app: FastAPI, settings: Settings) -> None:
    """Premium reminders and plan closing (services/premium_lifecycle.py), every PREMIUM_JOB_MINUTES."""
    from app.services.mailer import LogMailer, SmtpMailer
    from app.services.premium_lifecycle import run_once

    await asyncio.sleep(60)  # let the API finish starting
    while True:
        try:
            mailer = SmtpMailer(settings) if settings.smtp_host else LogMailer()
            async with app.state.sessionmaker() as session:
                report = await run_once(session, mailer, settings.public_base_url)
            if report.reminded or report.expired:
                logging.getLogger(__name__).info("premium job: %s", report.as_dict())
        except asyncio.CancelledError:
            raise
        except Exception:  # noqa: BLE001 - try again next round
            logging.getLogger(__name__).exception("premium job failed")
        await asyncio.sleep(settings.premium_job_minutes * 60)


def create_app(settings: Settings | None = None) -> FastAPI:
    settings = settings or get_settings()

    @asynccontextmanager
    async def lifespan(app: FastAPI) -> AsyncIterator[None]:
        engine = make_engine(settings.database_url, null_pool=settings.db_null_pool)
        app.state.engine = engine
        app.state.sessionmaker = make_sessionmaker(engine)
        app.state.queue = ArqQueue(settings.redis_url)  # connects lazily on the first submission
        job = asyncio.create_task(_premium_job(app, settings)) if settings.premium_job_minutes > 0 else None
        try:
            yield
        finally:
            if job is not None:
                job.cancel()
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

    @app.middleware("http")
    async def security_headers(request: Request, call_next):  # type: ignore[no-untyped-def]
        response: Response = await call_next(request)
        for name, value in SECURITY_HEADERS.items():
            response.headers.setdefault(name, value)
        docs = request.url.path in ("/docs", "/docs/oauth2-redirect", "/redoc")
        response.headers.setdefault("Content-Security-Policy", DOCS_CSP if docs else API_CSP)
        return response

    @app.get(f"{API_PREFIX}/health", tags=["meta"])
    async def health(session: SessionDep) -> dict[str, str]:
        await session.execute(text("SELECT 1"))
        return {"status": "ok"}

    for router in (
        auth.router,
        topics.router,
        problems.router,
        submissions.router,
        activity.router,
        community.router,
        notes.router,
        insight.router,
        notifications.router,
        learning.router,
        enrollments.router,
        tutor.router,
        payments.router,
        certificates.router,
        sanity.router,
        analytics.router,
        reference.router,
    ):
        app.include_router(router, prefix=API_PREFIX)
    return app


app = create_app()
