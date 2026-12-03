# apps/api/app/api/v1/activity.py
"""GET /api/me/activity - practice calendar of the signed-in learner."""

from __future__ import annotations

import datetime as dt
from typing import Annotated
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

from fastapi import APIRouter, Query

from app.api.deps import CurrentUser, SessionDep
from app.core.errors import ApiError
from app.schemas.activity import ActivityOut
from app.services import activity

router = APIRouter(prefix="/me", tags=["activity"])

MAX_RANGE_DAYS = 400


@router.get("/activity", response_model=ActivityOut)
async def get_activity(
    user: CurrentUser,
    session: SessionDep,
    from_date: Annotated[dt.date | None, Query(alias="from")] = None,
    to_date: Annotated[dt.date | None, Query(alias="to")] = None,
    tz: Annotated[str, Query(max_length=64)] = "UTC",
) -> ActivityOut:
    try:
        zone = ZoneInfo(tz)
    except (ZoneInfoNotFoundError, ValueError) as exc:
        raise ApiError(422, "invalid_timezone", f"Unknown time zone: {tz}") from exc
    today = dt.datetime.now(zone).date()
    to_date = to_date or today
    from_date = from_date or to_date.replace(day=1)
    if from_date > to_date:
        raise ApiError(422, "invalid_range", "'from' must be on or before 'to'")
    if (to_date - from_date).days > MAX_RANGE_DAYS:
        raise ApiError(422, "invalid_range", f"At most {MAX_RANGE_DAYS} days per request")
    return ActivityOut(
        from_date=from_date,
        to_date=to_date,
        timezone=tz,
        days=await activity.days(session, user.id, from_date, to_date, tz),
        current_streak=await activity.current_streak(session, user.id, today, tz),
        total_solved=await activity.total_solved(session, user.id),
    )
