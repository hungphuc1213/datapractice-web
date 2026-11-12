# apps/api/app/services/queue.py
"""Job queue (arq on Redis) + Redis rate limiting. The API only enqueues; apps/worker grades.

The connection is opened lazily on first use, so catalog endpoints keep working when Redis is down;
submitting then answers 503.
"""

from __future__ import annotations

import asyncio
import uuid
from typing import Protocol

from fastapi import Request

from app.core.errors import ApiError

JOB_NAME = "grade_submission"  # must match apps/worker/worker/main.py


class Queue(Protocol):
    async def enqueue(self, submission_id: uuid.UUID) -> None: ...
    async def allow(self, key: str, limit: int, window_s: int) -> bool: ...


class ArqQueue:
    def __init__(self, redis_url: str) -> None:
        self.redis_url = redis_url
        self._pool = None
        self._lock = asyncio.Lock()

    async def _get_pool(self):  # type: ignore[no-untyped-def]
        if self._pool is None:
            async with self._lock:
                if self._pool is None:
                    from arq import create_pool
                    from arq.connections import RedisSettings

                    try:
                        self._pool = await create_pool(RedisSettings.from_dsn(self.redis_url))
                    except Exception as exc:
                        raise ApiError(503, "queue_unavailable", "Grading is temporarily unavailable") from exc
        return self._pool

    async def enqueue(self, submission_id: uuid.UUID) -> None:
        pool = await self._get_pool()
        # Stable job id: enqueuing the same submission twice is a no-op.
        await pool.enqueue_job(JOB_NAME, str(submission_id), _job_id=f"grade:{submission_id}")

    async def allow(self, key: str, limit: int, window_s: int) -> bool:
        """Fixed-window counter: at most `limit` hits per `window_s` seconds for `key`."""
        pool = await self._get_pool()
        async with pool.pipeline(transaction=True) as pipe:
            pipe.incr(key)
            pipe.expire(key, window_s, nx=True)
            count, _ = await pipe.execute()
        return int(count) <= limit

    async def close(self) -> None:
        if self._pool is not None:
            await self._pool.aclose()


def get_queue(request: Request) -> Queue:
    """FastAPI dependency (overridden in tests). The queue is created in the app lifespan."""
    return request.app.state.queue
