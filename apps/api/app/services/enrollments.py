# apps/api/app/services/enrollments.py
"""Course enrollments: counts per course, the caller's courses and the latest enrollments (social proof)."""

from __future__ import annotations

import uuid
from typing import get_args

from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from app.schemas.catalog import Course
from app.schemas.enrollments import EnrollmentsOut, EnrollOut, RecentEnrollment
from app.services.names import public_name_sql

COURSES: tuple[str, ...] = get_args(Course)
RECENT_LIMIT = 30

COUNTS_SQL = text(
    """
    SELECT e.course, count(*) AS n
    FROM course_enrollments e JOIN users u ON u.id = e.user_id AND u.is_active
    GROUP BY e.course
    """
)
MINE_SQL = text("SELECT course FROM course_enrollments WHERE user_id = :user_id ORDER BY enrolled_at")
RECENT_SQL = text(
    f"""
    SELECT e.course, {public_name_sql("u")} AS name, e.enrolled_at
    FROM course_enrollments e JOIN users u ON u.id = e.user_id AND u.is_active AND u.role = 'student'
    ORDER BY e.enrolled_at DESC
    LIMIT :limit
    """
)
ENROLL_SQL = text(
    "INSERT INTO course_enrollments (user_id, course) VALUES (:user_id, :course) ON CONFLICT DO NOTHING"
)
UNENROLL_SQL = text("DELETE FROM course_enrollments WHERE user_id = :user_id AND course = :course")
COUNT_ONE_SQL = text(
    """
    SELECT count(*) FROM course_enrollments e JOIN users u ON u.id = e.user_id AND u.is_active
    WHERE e.course = :course
    """
)


async def overview(session: AsyncSession, user_id: uuid.UUID | None) -> EnrollmentsOut:
    counts = {c: 0 for c in COURSES}
    for row in (await session.execute(COUNTS_SQL)).all():
        counts[row.course] = int(row.n)
    mine = [] if user_id is None else [r.course for r in (await session.execute(MINE_SQL, {"user_id": user_id})).all()]
    # Guests get the counts only (audit A2): no names of other learners without an account.
    recent = (
        []
        if user_id is None
        else [
            RecentEnrollment(course=r.course, name=r.name, enrolled_at=r.enrolled_at)
            for r in (await session.execute(RECENT_SQL, {"limit": RECENT_LIMIT})).all()
        ]
    )
    return EnrollmentsOut(counts=counts, mine=mine, recent=recent)  # type: ignore[arg-type]


async def set_enrolled(session: AsyncSession, user_id: uuid.UUID, course: str, on: bool) -> EnrollOut:
    params = {"user_id": user_id, "course": course}
    await session.execute(ENROLL_SQL if on else UNENROLL_SQL, params)
    await session.commit()
    count = int((await session.execute(COUNT_ONE_SQL, {"course": course})).scalar_one())
    return EnrollOut(course=course, enrolled=on, count=count)  # type: ignore[arg-type]
