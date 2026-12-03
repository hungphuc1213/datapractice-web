# apps/api/app/services/timer.py
"""Solve timer (decision 2026-11-17): active time on a problem page, frozen at the first Accepted submit.

The web sends heartbeats with the visible time since its last beat. The server caps each beat by the
wall-clock time since the previous one (+ slack), so a client cannot add more time than really passed.
The worker freezes active_ms into solve_ms in the same transaction that stores the first AC.
"""

from __future__ import annotations

import uuid

from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from app.schemas.catalog import TimerOut

MAX_BEAT_MS = 120_000  # one heartbeat never adds more than 2 minutes
SLACK_MS = 5_000

# Parameters are cast explicitly: asyncpg infers the type of an untyped bind inside LEAST() as text, which
# made every heartbeat fail with "active_ms is bigint but expression is text" (HTTP 500, audit B3).
BEAT_SQL = text(
    """
    INSERT INTO problem_timers (user_id, problem_id, active_ms, updated_at)
    VALUES (:user_id, :problem_id, LEAST(CAST(:elapsed AS bigint), CAST(:max_beat AS bigint)), now())
    ON CONFLICT (user_id, problem_id) DO UPDATE SET
        active_ms = problem_timers.active_ms + CASE
            WHEN problem_timers.solve_ms IS NOT NULL THEN 0
            ELSE LEAST(
                CAST(:elapsed AS bigint),
                CAST(:max_beat AS bigint),
                CAST(EXTRACT(EPOCH FROM (now() - problem_timers.updated_at)) * 1000 AS bigint) + CAST(:slack AS bigint)
            )
        END,
        updated_at = now()
    RETURNING active_ms, solve_ms
    """
)

GET_SQL = text("SELECT active_ms, solve_ms FROM problem_timers WHERE user_id = :user_id AND problem_id = :problem_id")


async def get_timer(session: AsyncSession, user_id: uuid.UUID, problem_id: int) -> TimerOut:
    row = (await session.execute(GET_SQL, {"user_id": user_id, "problem_id": problem_id})).first()
    if row is None:
        return TimerOut(active_ms=0, solve_ms=None)
    return TimerOut(active_ms=int(row.active_ms), solve_ms=None if row.solve_ms is None else int(row.solve_ms))


async def beat(session: AsyncSession, user_id: uuid.UUID, problem_id: int, elapsed_ms: int) -> TimerOut:
    row = (
        await session.execute(
            BEAT_SQL,
            {
                "user_id": user_id,
                "problem_id": problem_id,
                "elapsed": max(0, elapsed_ms),
                "max_beat": MAX_BEAT_MS,
                "slack": SLACK_MS,
            },
        )
    ).one()
    await session.commit()
    return TimerOut(active_ms=int(row.active_ms), solve_ms=None if row.solve_ms is None else int(row.solve_ms))
