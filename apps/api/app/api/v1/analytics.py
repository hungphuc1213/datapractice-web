"""Admin learner analytics (owner request 2026-12-15).

Admin:  GET /api/admin/analytics?period=7d|30d|90d|365d|all&tz=<IANA zone>&lang=vi|en
        Totals, the period's figures vs the previous period, the signup -> Premium funnel, trend buckets,
        per-course participation and conversion, the hardest problems, top and newest learners
        (services/analytics.py has the definitions).
"""

from __future__ import annotations

from typing import Any, Literal

from fastapi import APIRouter

from app.api.deps import AdminUser, SessionDep
from app.services import analytics

router = APIRouter(tags=["admin"])


@router.get("/admin/analytics")
async def admin_analytics(
    _admin: AdminUser,
    session: SessionDep,
    period: Literal["7d", "30d", "90d", "365d", "all"] = "30d",
    tz: str = "Asia/Ho_Chi_Minh",
    lang: Literal["vi", "en"] = "vi",
) -> dict[str, Any]:
    return await analytics.dashboard(session, period, tz, lang)
