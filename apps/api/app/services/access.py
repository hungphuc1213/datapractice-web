# apps/api/app/services/access.py
"""Who may solve what: free topics for every signed-in learner, everything else for Premium / admins."""

from __future__ import annotations

import datetime as dt
from typing import Literal

from app.core.config import Settings
from app.core.errors import ApiError
from app.models import User

Access = Literal["free", "premium"]


# Whole courses that are free (mirror of services/catalog.py FREE_COURSES; kept here to avoid an import cycle).
FREE_COURSES = frozenset({"foundations"})


def topic_access(topic_slug: str, settings: Settings, course: str | None = None) -> Access:
    if topic_slug in settings.free_topics or (course is not None and course in FREE_COURSES):
        return "free"
    return "premium"


def has_premium(user: User | None, now: dt.datetime | None = None) -> bool:
    if user is None:
        return False
    if user.role == "admin":
        return True
    if user.plan != "premium":
        return False
    return user.premium_until is None or user.premium_until > (now or dt.datetime.now(dt.UTC))


def can_open_topic(user: User | None, topic_slug: str, settings: Settings, course: str | None = None) -> bool:
    """Full lesson + quizzes of a topic: free topics for everyone, Premium topics for Premium / admins."""
    return topic_access(topic_slug, settings, course) == "free" or has_premium(user)


def require_access(user: User, topic_slug: str, settings: Settings) -> None:
    """Raise 403 premium_required when a free learner opens a Premium problem."""
    if topic_access(topic_slug, settings) == "premium" and not has_premium(user):
        raise ApiError(403, "premium_required", "This problem is part of Premium. Upgrade to unlock it.")


def require_view_access(user: User | None, topic_slug: str, settings: Settings) -> None:
    """Reading a problem (statement, sample data): guests too for free topics (UI audit 2026-12-03: guests see the
    statement and the editor and are asked to sign in only on Run / Submit). Premium topics: 401 for guests
    (sign in first), 403 premium_required for Free learners."""
    if topic_access(topic_slug, settings) == "free":
        return
    if user is None:
        raise ApiError(401, "unauthorized", "Sign in to open this problem")
    require_access(user, topic_slug, settings)
