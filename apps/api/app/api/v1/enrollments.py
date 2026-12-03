# apps/api/app/api/v1/enrollments.py
"""Course enrollments.

GET    /api/courses/enrollments        counts per course, my courses, latest enrollments (guests: mine = [])
POST   /api/courses/{course}/enroll    enroll (idempotent)
DELETE /api/courses/{course}/enroll    leave the course
"""

from __future__ import annotations

from fastapi import APIRouter

from app.api.deps import CurrentUser, OptionalUser, SessionDep
from app.schemas.catalog import Course
from app.schemas.enrollments import EnrollmentsOut, EnrollOut
from app.services import enrollments

router = APIRouter(prefix="/courses", tags=["enrollments"])


@router.get("/enrollments", response_model=EnrollmentsOut)
async def get_enrollments(user: OptionalUser, session: SessionDep) -> EnrollmentsOut:
    return await enrollments.overview(session, user.id if user else None)


@router.post("/{course}/enroll", response_model=EnrollOut)
async def enroll(course: Course, user: CurrentUser, session: SessionDep) -> EnrollOut:
    return await enrollments.set_enrolled(session, user.id, course, True)


@router.delete("/{course}/enroll", response_model=EnrollOut)
async def unenroll(course: Course, user: CurrentUser, session: SessionDep) -> EnrollOut:
    return await enrollments.set_enrolled(session, user.id, course, False)
