# apps/worker/worker/main.py
"""arq worker. Start it with Docker Desktop running (after `pip install -e "apps/worker[dev]"`):

    arq worker.main.WorkerSettings
    # or: practice-worker

Job: grade_submission(submission_id) enqueued by the API (POST /api/submissions). Grading is
blocking (Docker, files, psycopg), so each job runs in a thread; max_jobs = WORKER_CONCURRENCY.
"""

from __future__ import annotations

import asyncio
import logging
import os
import uuid
from typing import Any, ClassVar

from arq.connections import RedisSettings

from worker import repo
from worker.config import get_settings, libpq_url
from worker.grading import Deps
from worker.grading import grade_submission as grade_sync
from worker.sandbox import DockerSandbox
from worker.storage import make_store

log = logging.getLogger("worker")

JOB_NAME = "grade_submission"  # the API enqueues this name
STALE_RUNNING_S = 900


def _connect_factory(database_url: str) -> Any:
    import psycopg

    url = libpq_url(database_url)
    return lambda: psycopg.connect(url, autocommit=True)


async def grade_submission(ctx: dict[str, Any], submission_id: str) -> str | None:
    deps: Deps = ctx["deps"]
    return await asyncio.to_thread(grade_sync, deps, uuid.UUID(submission_id))


async def startup(ctx: dict[str, Any]) -> None:
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s: %(message)s")
    settings = get_settings()
    deps = Deps(
        settings=settings,
        connect=_connect_factory(settings.database_url),
        store=make_store(settings),
        sandbox=DockerSandbox(volume=settings.sandbox_volume, volume_root=settings.sandbox_volume_root),
    )
    ctx["deps"] = deps
    # Recover after a crash: running too long -> queued again, then make sure every queued job is enqueued.
    with deps.connect() as conn:
        stale = repo.requeue_stale(conn, STALE_RUNNING_S)
        queued = repo.queued_ids(conn)
    if stale:
        log.warning("re-queued %d stale submission(s)", len(stale))
    for sid in queued:
        # Same job id as the API uses: arq ignores it if the job is already queued.
        await ctx["redis"].enqueue_job(JOB_NAME, str(sid), _job_id=f"grade:{sid}")
    _check_sandbox_images(
        deps.sandbox,
        (settings.sandbox_image_sql, settings.sandbox_image_python, settings.sandbox_image_excel, settings.sandbox_image_git),
    )
    log.info(
        "worker ready (concurrency=%d, images: sql=%s, python=%s, excel=%s, git=%s)",
        settings.worker_concurrency,
        settings.sandbox_image_sql,
        settings.sandbox_image_python,
        settings.sandbox_image_excel,
        settings.sandbox_image_git,
    )


def _check_sandbox_images(sandbox: DockerSandbox, images: tuple[str, ...]) -> None:
    """A missing sandbox image turns every submission of that type into SE: say so loudly at start-up."""
    for image in images:
        try:
            sandbox.client.images.get(image)
        except Exception:
            log.error(
                "sandbox image %s not found: every submission of this type will be SE. "
                "Build it with scripts/update_local.cmd (or docker build -f sandboxes/<type>/Dockerfile).",
                image,
            )


class WorkerSettings:
    functions: ClassVar[list[Any]] = [grade_submission]
    on_startup = startup
    redis_settings = RedisSettings.from_dsn(get_settings().redis_url)
    max_jobs = get_settings().worker_concurrency
    job_timeout = get_settings().job_timeout_s
    keep_result = 60
    poll_delay = 0.1  # pick a new job up within 0.1 s (arq default 0.5 s)
    max_tries = 2  # a crashed job is retried once; grade_sync is idempotent (claim queued only)
    handle_signals = os.name != "nt"  # Windows event loops have no add_signal_handler (Ctrl+C still works)


def run() -> None:
    from arq import run_worker

    run_worker(WorkerSettings)  # type: ignore[arg-type]
