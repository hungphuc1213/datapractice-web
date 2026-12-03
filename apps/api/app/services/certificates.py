# apps/api/app/services/certificates.py
"""Certificates (audit B7, decision 2026-12-03).

Issued only when the server confirms the work: a topic = every published problem of the topic solved; a course =
every published problem of the course solved, or, for a theory-only course (no problems), every lesson marked as
learned. `issued_at` = the last first-solve (or learned_at) time, so the date never changes with the viewing day.
The holder name is the account's full name (the learner prints / shares the certificate themselves).
"""

from __future__ import annotations

import datetime as dt
import secrets
import uuid
from typing import Any

from sqlalchemy import text
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from app.schemas.certificates import CertificateOut

# Course names on certificates: English names everywhere (decision 2026-12-03). Mirror of course.<key>.title.
COURSE_TITLES = {
    "foundations": "Data Foundations",
    "sql": "SQL for Data Analysis",
    "pyb": "Python Beginner",
    "pyi": "Python Intermediate",
    "python": "Python for Data Analysis",
    "excel": "Excel for Data Analysis",
    "stats": "Statistics for Data Analysis",
    "viz": "Data Visualization",
    "ct": "Critical Thinking & Problem Solving",
    "kpi": "KPI Metrics",
    "story": "Data Storytelling",
    "git": "Git for Data Analysis",
}
ALPHABET = "23456789ABCDEFGHJKLMNPQRSTUVWXYZ"  # no 0/O/1/I: easy to read aloud and type

TOPIC_PROGRESS_SQL = text(
    """
    SELECT t.title, count(p.id) AS total,
           count(g.problem_id) FILTER (WHERE g.status = 'solved') AS done,
           max(g.first_solved_at) FILTER (WHERE g.status = 'solved') AS last_at
    FROM topics t
    JOIN problems p ON p.topic_id = t.id AND p.is_published
    LEFT JOIN user_problem_progress g ON g.problem_id = p.id AND g.user_id = :user_id
    WHERE t.slug = :ref AND t.is_published
    GROUP BY t.id, t.title
    """
)
COURSE_PROBLEMS_SQL = text(
    """
    SELECT count(p.id) AS total,
           count(g.problem_id) FILTER (WHERE g.status = 'solved') AS done,
           max(g.first_solved_at) FILTER (WHERE g.status = 'solved') AS last_at
    FROM topics t
    JOIN problems p ON p.topic_id = t.id AND p.is_published
    LEFT JOIN user_problem_progress g ON g.problem_id = p.id AND g.user_id = :user_id
    WHERE t.course = :ref AND t.is_published
    """
)
COURSE_LESSONS_SQL = text(
    """
    SELECT count(t.id) AS total, count(lp.topic_id) AS done, max(lp.learned_at) AS last_at
    FROM topics t
    LEFT JOIN lesson_progress lp ON lp.topic_id = t.id AND lp.user_id = :user_id
    WHERE t.course = :ref AND t.is_published
    """
)
SELECT_SQL = text(
    """
    SELECT c.id, c.kind, c.ref, c.title, c.issued_at, u.full_name, u.email
    FROM certificates c JOIN users u ON u.id = c.user_id
    WHERE {where}
    ORDER BY c.issued_at DESC
    """
)
INSERT_SQL = text(
    """
    INSERT INTO certificates (id, user_id, kind, ref, title, issued_at)
    VALUES (:id, :user_id, :kind, :ref, :title, :issued_at)
    ON CONFLICT (user_id, kind, ref) DO NOTHING
    """
)


def new_id() -> str:
    return "LY-" + "".join(secrets.choice(ALPHABET) for _ in range(8))


def _out(r: Any) -> CertificateOut:
    holder = " ".join((r.full_name or "").split()) or r.email.split("@")[0]
    return CertificateOut(id=r.id, kind=r.kind, ref=r.ref, title=r.title, holder=holder, issued_at=r.issued_at)


async def progress(
    session: AsyncSession, user_id: uuid.UUID, kind: str, ref: str
) -> tuple[str, int, int, dt.datetime | None] | None:
    """(title, done, total, completed_at) or None when the course / topic does not exist."""
    params = {"user_id": user_id, "ref": ref}
    if kind == "topic":
        r = (await session.execute(TOPIC_PROGRESS_SQL, params)).first()
        return None if r is None else (r.title, int(r.done), int(r.total), r.last_at)
    if ref not in COURSE_TITLES:
        return None
    r = (await session.execute(COURSE_PROBLEMS_SQL, params)).one()
    if int(r.total) == 0:  # theory-only course: lessons
        r = (await session.execute(COURSE_LESSONS_SQL, params)).one()
        if int(r.total) == 0:
            return None
    return COURSE_TITLES[ref], int(r.done), int(r.total), r.last_at


async def issue(session: AsyncSession, user_id: uuid.UUID, kind: str, ref: str) -> CertificateOut | None | bool:
    """The certificate (new or existing); None = unknown course / topic; False = not completed yet."""
    found = await progress(session, user_id, kind, ref)
    if found is None:
        return None
    title, done, total, completed_at = found
    if total == 0 or done < total:
        return False
    for _ in range(5):  # retry on the (very unlikely) id collision
        try:
            await session.execute(
                INSERT_SQL,
                {"id": new_id(), "user_id": user_id, "kind": kind, "ref": ref, "title": title,
                 "issued_at": completed_at or dt.datetime.now(dt.UTC)},
            )
            await session.commit()
            break
        except IntegrityError:  # primary key collision: try another id
            await session.rollback()
    where = "c.user_id = :user_id AND c.kind = :kind AND c.ref = :ref"
    row = (await session.execute(text(SELECT_SQL.text.format(where=where)), {"user_id": user_id, "kind": kind, "ref": ref})).first()
    return None if row is None else _out(row)


async def mine(session: AsyncSession, user_id: uuid.UUID) -> list[CertificateOut]:
    rows = (await session.execute(text(SELECT_SQL.text.format(where="c.user_id = :user_id")), {"user_id": user_id})).all()
    return [_out(r) for r in rows]


async def verify(session: AsyncSession, cert_id: str) -> CertificateOut | None:
    row = (
        await session.execute(text(SELECT_SQL.text.format(where="c.id = :id")), {"id": cert_id.strip().upper()})
    ).first()
    return None if row is None else _out(row)
