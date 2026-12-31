"""Learner analytics for the admin dashboard (owner request 2026-12-15).

Who counts: active accounts with role 'student' (admins and disabled accounts are left out everywhere).
"Activity" = any submission (Run or Submit), a lesson marked as learned or a quiz attempt.

Periods: the last N days (7 / 30 / 90 / 365) ending now, never before DATA_START, compared with the N days
before when that window also lies after DATA_START; "all" = since DATA_START, without a comparison. Buckets of the trend charts are days up to 90 days, then weeks
(365 days) or months (all time), in the admin's time zone.

Every figure is computed by a small query and assembled here, so each number has one plain definition
(the dashboard prints the same definitions under the charts).
"""

from __future__ import annotations

import datetime as dt
from typing import Any
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from app.services.names import public_name

PERIODS: dict[str, int | None] = {"7d": 7, "30d": 30, "90d": 90, "365d": 365, "all": None}
COURSES = ("foundations", "excel", "sql", "sqli", "pyb", "pyi", "python", "stats", "git", "pbi", "pbii", "ai", "ct", "kpi", "viz", "story", "ecom", "bank", "scm", "mkt", "hr", "mfg", "saas", "health")

# Every learning action of a learner, with its time.
ACTIVITY = """
    SELECT s.user_id, s.created_at AS at FROM submissions s
    UNION ALL SELECT lp.user_id, lp.learned_at FROM lesson_progress lp
    UNION ALL SELECT qa.user_id, qa.updated_at FROM quiz_attempts qa
"""

# Counting starts on 15/12/2026 00:00 Vietnam time (owner request 2026-12-15). A learner counts when they came
# to the site since then: signed up, signed in (users.last_login_at) or did any learning action. Older accounts
# that came back count too; every event (submission, lesson, quiz, enrollment, payment) is taken from that date.
DATA_START = dt.datetime(2026, 12, 14, 17, 0, tzinfo=dt.timezone.utc)
S = "TIMESTAMPTZ '2026-12-14 17:00:00+00'"
# The owner's own test account (former admin, owner request 2026-12-15): never counted.
EXCLUDED_EMAILS = ("lehungphuc1407@gmail.com",)
_EXCLUDED = ", ".join(f"'{e}'" for e in EXCLUDED_EMAILS)
PRESENT = (
    f"(u.created_at >= {S} OR u.last_login_at >= {S} "
    f"OR EXISTS (SELECT 1 FROM ({ACTIVITY}) z WHERE z.user_id = u.id AND z.at >= {S}))"
)
STUDENT = f"u.role = 'student' AND u.is_active AND lower(u.email) NOT IN ({_EXCLUDED}) AND {PRESENT}"




def safe_zone(tz: str | None) -> str:
    try:
        ZoneInfo(tz or "")
        return tz  # type: ignore[return-value]
    except (ZoneInfoNotFoundError, ValueError):
        return "Asia/Ho_Chi_Minh"


async def _one(session: AsyncSession, sql: str, **params: Any) -> Any:
    return (await session.execute(text(sql), params)).scalar_one()


async def _rows(session: AsyncSession, sql: str, **params: Any) -> list[Any]:
    return list((await session.execute(text(sql), params)).all())


async def _window_counts(session: AsyncSession, a: dt.datetime, b: dt.datetime) -> dict[str, int]:
    """Figures of one time window [a, b)."""
    p = {"a": a, "b": b}
    # Half-open window [a, b).
    return {
        "signups": int(await _one(session, f"SELECT count(*) FROM users u WHERE {STUDENT} AND u.created_at >= CAST(:a AS timestamptz) AND u.created_at < CAST(:b AS timestamptz)", **p)),
        "active": int(
            await _one(
                session,
                f"SELECT count(DISTINCT a.user_id) FROM ({ACTIVITY}) a JOIN users u ON u.id = a.user_id "
                f"WHERE {STUDENT} AND a.at >= CAST(:a AS timestamptz) AND a.at < CAST(:b AS timestamptz)",
                **p,
            )
        ),
        "submits": int(
            await _one(
                session,
                f"SELECT count(*) FROM submissions s JOIN users u ON u.id = s.user_id "
                f"WHERE {STUDENT} AND s.mode = 'submit' AND s.created_at >= CAST(:a AS timestamptz) AND s.created_at < CAST(:b AS timestamptz)",
                **p,
            )
        ),
        "solves": int(
            await _one(
                session,
                f"SELECT count(*) FROM user_problem_progress g JOIN users u ON u.id = g.user_id "
                f"WHERE {STUDENT} AND g.status = 'solved' AND g.first_solved_at >= CAST(:a AS timestamptz) AND g.first_solved_at < CAST(:b AS timestamptz)",
                **p,
            )
        ),
        "enrollments": int(
            await _one(
                session,
                f"SELECT count(*) FROM course_enrollments e JOIN users u ON u.id = e.user_id "
                f"WHERE {STUDENT} AND e.enrolled_at >= CAST(:a AS timestamptz) AND e.enrolled_at < CAST(:b AS timestamptz)",
                **p,
            )
        ),
        "paid_orders": int(
            await _one(session, f"SELECT count(*) FROM payment_orders o JOIN users u ON u.id = o.user_id WHERE {STUDENT} AND o.status = 'paid' AND o.decided_at >= CAST(:a AS timestamptz) AND o.decided_at < CAST(:b AS timestamptz)", **p)
        ),
        "revenue": int(
            await _one(
                session,
                f"SELECT coalesce(sum(o.amount), 0) FROM payment_orders o JOIN users u ON u.id = o.user_id WHERE {STUDENT} AND o.status = 'paid' AND o.decided_at >= CAST(:a AS timestamptz) AND o.decided_at < CAST(:b AS timestamptz)",
                **p,
            )
        ),
    }


PARTICIPATION_STEPS = ("lessons", "quizzes", "runs", "submits", "solves", "enrollments", "paid")


async def _participation(session: AsyncSession, since: dt.datetime) -> dict[str, Any]:
    """Distinct learners (and number of actions) per kind of action since `since`, plus who came to the site."""
    w = "CAST(:since AS timestamptz)"
    parts = {
        "lessons": f"SELECT lp.user_id FROM lesson_progress lp WHERE lp.learned_at >= {w}",
        "quizzes": f"SELECT qa.user_id FROM quiz_attempts qa WHERE qa.updated_at >= {w}",
        "runs": f"SELECT s.user_id FROM submissions s WHERE s.mode = 'run' AND s.created_at >= {w}",
        "submits": f"SELECT s.user_id FROM submissions s WHERE s.mode = 'submit' AND s.created_at >= {w}",
        "solves": f"SELECT g.user_id FROM user_problem_progress g WHERE g.status = 'solved' AND g.first_solved_at >= {w}",
        "enrollments": f"SELECT e.user_id FROM course_enrollments e WHERE e.enrolled_at >= {w}",
        "paid": f"SELECT o.user_id FROM payment_orders o WHERE o.status = 'paid' AND o.decided_at >= {w}",
    }
    steps = []
    for key in PARTICIPATION_STEPS:
        r = (
            await session.execute(
                text(
                    f"SELECT count(DISTINCT x.user_id) AS users, count(*) AS actions FROM ({parts[key]}) x "
                    f"JOIN users u ON u.id = x.user_id WHERE {STUDENT}"
                ),
                {"since": since},
            )
        ).one()
        steps.append({"key": key, "users": int(r.users), "actions": int(r.actions)})
    head = (
        await session.execute(
            text(
                f"""SELECT count(*) FILTER (WHERE u.created_at >= {w} OR u.last_login_at >= {w}
                                             OR EXISTS (SELECT 1 FROM ({ACTIVITY}) a WHERE a.user_id = u.id AND a.at >= {w}))
                           AS visited,
                           count(*) FILTER (WHERE u.created_at >= {w}) AS signed_up
                    FROM users u WHERE {STUDENT}"""
            ),
            {"since": since},
        )
    ).one()
    visited, signed_up = int(head.visited), int(head.signed_up)
    return {"visited": visited, "signed_up": signed_up, "returning": max(0, visited - signed_up), "steps": steps}


async def _funnel(session: AsyncSession, since: dt.datetime) -> list[dict[str, Any]]:
    """Learners who signed up in the period (cohort), and how far each one got (ever)."""
    row = (
        await session.execute(
            text(
                f"""
                WITH c AS (SELECT u.id FROM users u WHERE {STUDENT} AND u.created_at >= CAST(:since AS timestamptz)),
                     solved AS (SELECT g.user_id, count(*) AS n FROM user_problem_progress g
                                WHERE g.status = 'solved' GROUP BY g.user_id),
                     act AS (SELECT DISTINCT a.user_id FROM ({ACTIVITY}) a)
                SELECT count(*) AS signed_up,
                       count(*) FILTER (WHERE EXISTS (SELECT 1 FROM course_enrollments e WHERE e.user_id = c.id)) AS enrolled,
                       count(*) FILTER (WHERE c.id IN (SELECT user_id FROM act)) AS started,
                       count(*) FILTER (WHERE EXISTS (SELECT 1 FROM submissions s
                                                      WHERE s.user_id = c.id AND s.mode = 'submit')) AS submitted,
                       count(*) FILTER (WHERE coalesce((SELECT n FROM solved WHERE solved.user_id = c.id), 0) >= 1) AS solved1,
                       count(*) FILTER (WHERE coalesce((SELECT n FROM solved WHERE solved.user_id = c.id), 0) >= 10) AS solved10,
                       count(*) FILTER (WHERE EXISTS (SELECT 1 FROM payment_orders o
                                                      WHERE o.user_id = c.id AND o.status = 'paid')) AS paid
                FROM c
                """
            ),
            {"since": since},
        )
    ).one()
    keys = ("signed_up", "enrolled", "started", "submitted", "solved1", "solved10", "paid")
    return [{"key": k, "count": int(getattr(row, k))} for k in keys]


async def _series(session: AsyncSession, since: dt.datetime, unit: str, tz: str) -> list[dict[str, Any]]:
    p = {"since": since, "unit": unit, "tz": tz}
    bucket = "date_trunc(CAST(:unit AS text), {col} AT TIME ZONE CAST(:tz AS text))"
    sql = f"""
        WITH b AS (
            SELECT generate_series(
                date_trunc(CAST(:unit AS text), CAST(:since AS timestamptz) AT TIME ZONE CAST(:tz AS text)),
                date_trunc(CAST(:unit AS text), now() AT TIME ZONE CAST(:tz AS text)),
                CAST('1 ' || CAST(:unit AS text) AS interval)) AS d
        ),
        sig AS (SELECT {bucket.format(col='u.created_at')} AS d, count(*) AS n FROM users u
                WHERE {STUDENT} AND u.created_at >= CAST(:since AS timestamptz) GROUP BY 1),
        act AS (SELECT {bucket.format(col='a.at')} AS d, count(DISTINCT a.user_id) AS n
                FROM ({ACTIVITY}) a JOIN users u ON u.id = a.user_id
                WHERE {STUDENT} AND a.at >= CAST(:since AS timestamptz) GROUP BY 1),
        sub AS (SELECT {bucket.format(col='s.created_at')} AS d, count(*) AS n
                FROM submissions s JOIN users u ON u.id = s.user_id
                WHERE {STUDENT} AND s.mode = 'submit' AND s.created_at >= CAST(:since AS timestamptz) GROUP BY 1),
        sol AS (SELECT {bucket.format(col='g.first_solved_at')} AS d, count(*) AS n
                FROM user_problem_progress g JOIN users u ON u.id = g.user_id
                WHERE {STUDENT} AND g.status = 'solved' AND g.first_solved_at >= CAST(:since AS timestamptz) GROUP BY 1)
        SELECT b.d, coalesce(sig.n, 0) AS signups, coalesce(act.n, 0) AS active,
               coalesce(sub.n, 0) AS submits, coalesce(sol.n, 0) AS solves
        FROM b LEFT JOIN sig ON sig.d = b.d LEFT JOIN act ON act.d = b.d
               LEFT JOIN sub ON sub.d = b.d LEFT JOIN sol ON sol.d = b.d
        ORDER BY b.d
    """
    return [
        {"date": r.d.date().isoformat(), "signups": int(r.signups), "active": int(r.active),
         "submits": int(r.submits), "solves": int(r.solves)}
        for r in await _rows(session, sql, **p)
    ]


async def _courses(session: AsyncSession, since: dt.datetime) -> list[dict[str, Any]]:
    """Per course, all time (except new_enrolled: in the period)."""
    out: dict[str, dict[str, Any]] = {
        c: {"course": c, "problems": 0, "lessons": 0, "enrolled": 0, "new_enrolled": 0, "started": 0, "solvers": 0,
            "completed": 0, "avg_progress": 0.0, "submits": 0, "accepted": 0}
        for c in COURSES
    }
    for r in await _rows(
        session,
        """SELECT t.course, count(p.id) AS problems FROM topics t
           JOIN problems p ON p.topic_id = t.id AND p.is_published
           WHERE t.is_published GROUP BY t.course""",
    ):
        if r.course in out:
            out[r.course]["problems"] = int(r.problems)
    for r in await _rows(
        session,
        "SELECT t.course, count(*) AS n FROM topics t WHERE t.is_published AND t.lesson_md <> '' GROUP BY t.course",
    ):
        if r.course in out:
            out[r.course]["lessons"] = int(r.n)
    for r in await _rows(
        session,
        f"""SELECT e.course, count(*) AS n,
                   count(*) FILTER (WHERE e.enrolled_at >= CAST(:since AS timestamptz)) AS new_n
            FROM course_enrollments e JOIN users u ON u.id = e.user_id WHERE {STUDENT} AND e.enrolled_at >= {S}
            GROUP BY e.course""",
        since=since,
    ):
        if r.course in out:
            out[r.course]["enrolled"], out[r.course]["new_enrolled"] = int(r.n), int(r.new_n)
    for r in await _rows(
        session,
        f"""SELECT x.course, count(DISTINCT x.user_id) AS n FROM (
                SELECT s.user_id, t.course FROM submissions s JOIN problems p ON p.id = s.problem_id
                  JOIN topics t ON t.id = p.topic_id WHERE s.created_at >= {S}
                UNION SELECT lp.user_id, t.course FROM lesson_progress lp JOIN topics t ON t.id = lp.topic_id
                  WHERE lp.learned_at >= {S}
                UNION SELECT qa.user_id, t.course FROM quiz_attempts qa JOIN quizzes q ON q.id = qa.quiz_id
                  JOIN topics t ON t.id = q.topic_id WHERE qa.updated_at >= {S}
            ) x JOIN users u ON u.id = x.user_id WHERE {STUDENT} GROUP BY x.course""",
    ):
        if r.course in out:
            out[r.course]["started"] = int(r.n)
    for r in await _rows(
        session,
        f"""SELECT t.course, count(*) AS submits, count(*) FILTER (WHERE s.verdict = 'AC') AS accepted
            FROM submissions s JOIN users u ON u.id = s.user_id JOIN problems p ON p.id = s.problem_id
            JOIN topics t ON t.id = p.topic_id
            WHERE {STUDENT} AND s.mode = 'submit' AND s.created_at >= {S} GROUP BY t.course""",
    ):
        if r.course in out:
            out[r.course]["submits"], out[r.course]["accepted"] = int(r.submits), int(r.accepted)
    # Progress of each learner who started: solved problems / problems (practice courses) or learned lessons /
    # lessons (theory-only courses, which have no problems).
    solved = await _rows(
        session,
        f"""SELECT g.user_id, t.course, count(*) AS k FROM user_problem_progress g
            JOIN users u ON u.id = g.user_id JOIN problems p ON p.id = g.problem_id JOIN topics t ON t.id = p.topic_id
            WHERE {STUDENT} AND g.status = 'solved' AND g.first_solved_at >= {S} AND p.is_published
            GROUP BY g.user_id, t.course""",
    )
    learned = await _rows(
        session,
        f"""SELECT lp.user_id, t.course, count(*) AS k FROM lesson_progress lp
            JOIN users u ON u.id = lp.user_id JOIN topics t ON t.id = lp.topic_id
            WHERE {STUDENT} AND lp.learned_at >= {S} AND t.is_published AND t.lesson_md <> ''
            GROUP BY lp.user_id, t.course""",
    )
    ratios: dict[str, list[float]] = {c: [] for c in COURSES}
    for r in solved:
        c = out.get(r.course)
        if c and c["problems"]:
            c["solvers"] += 1
            ratio = min(1.0, int(r.k) / c["problems"])
            ratios[r.course].append(ratio)
            c["completed"] += ratio >= 1.0
    for r in learned:
        c = out.get(r.course)
        if c and not c["problems"] and c["lessons"]:
            c["solvers"] += 1  # theory course: "learned at least one lesson"
            ratio = min(1.0, int(r.k) / c["lessons"])
            ratios[r.course].append(ratio)
            c["completed"] += ratio >= 1.0
    for key, c in out.items():
        # Average over everyone who started the course (learners with nothing solved count as 0 %).
        c["avg_progress"] = round(100 * sum(ratios[key]) / c["started"], 1) if c["started"] else 0.0
        c["theory"] = c["problems"] == 0
    return list(out.values())


async def _hardest(session: AsyncSession, lang: str) -> list[dict[str, Any]]:
    title = "coalesce(nullif(p.title_vi, ''), p.title)" if lang == "vi" else "p.title"
    rows = await _rows(
        session,
        f"""SELECT p.slug, {title} AS title, t.slug AS topic_slug, t.course,
                   count(*) AS attempted, count(*) FILTER (WHERE g.status = 'solved') AS solved,
                   round(avg(g.attempts), 1) AS avg_attempts
            FROM user_problem_progress g JOIN users u ON u.id = g.user_id
            JOIN problems p ON p.id = g.problem_id JOIN topics t ON t.id = p.topic_id
            WHERE {STUDENT} AND g.updated_at >= {S}
            GROUP BY p.id, p.slug, p.title, p.title_vi, t.slug, t.course
            HAVING count(*) >= 2
            ORDER BY CAST(count(*) FILTER (WHERE g.status = 'solved') AS float) / count(*) ASC, avg(g.attempts) DESC, count(*) DESC
            LIMIT 40""",
    )
    return [
        {"slug": r.slug, "title": r.title, "topic_slug": r.topic_slug, "course": r.course,
         "attempted": int(r.attempted), "solved": int(r.solved), "avg_attempts": float(r.avg_attempts or 0)}
        for r in rows
    ]


LEARNER_COLUMNS = f"""
    u.id, coalesce(nullif(btrim(u.full_name), ''), u.email) AS name, u.email, u.created_at, u.plan, u.premium_until,
    (SELECT max(a.at) FROM ({ACTIVITY}) a WHERE a.user_id = u.id) AS last_active,
    (SELECT count(*) FROM course_enrollments e WHERE e.user_id = u.id) AS courses,
    (SELECT count(*) FROM user_problem_progress g WHERE g.user_id = u.id AND g.status = 'solved'
       AND g.first_solved_at >= {S}) AS solved
"""


def _learner(r: Any, now: dt.datetime) -> dict[str, Any]:
    premium = r.plan == "premium" and (r.premium_until is None or r.premium_until > now)
    return {
        "name": r.name, "email": r.email, "joined_at": r.created_at.isoformat(),
        "last_active": r.last_active.isoformat() if r.last_active else None,
        "courses": int(r.courses), "solved": int(r.solved), "premium": premium,
        "period_solved": int(getattr(r, "period_solved", 0) or 0),
    }


# Learning events of every counted learner since DATA_START, one row per learner, local day, course and kind,
# so the web can filter and re-aggregate everything in the browser (interactive dashboard, owner request
# 2026-12-16). Kinds: r = Run, s = Submit, a = accepted Submit, v = first correct solve, l = lesson learned,
# q = quiz taken, e = enrolled.
EVENTS_SQL = f"""
    SELECT x.user_id, (x.at AT TIME ZONE CAST(:tz AS text))::date AS d, x.course, x.kind, count(*) AS n
    FROM (
        SELECT s.user_id, s.created_at AS at, t.course, CASE WHEN s.mode = 'run' THEN 'r' ELSE 's' END AS kind
        FROM submissions s JOIN problems p ON p.id = s.problem_id JOIN topics t ON t.id = p.topic_id
        WHERE s.created_at >= {S}
        UNION ALL
        SELECT s.user_id, s.created_at, t.course, 'a'
        FROM submissions s JOIN problems p ON p.id = s.problem_id JOIN topics t ON t.id = p.topic_id
        WHERE s.created_at >= {S} AND s.mode = 'submit' AND s.verdict = 'AC'
        UNION ALL
        SELECT g.user_id, g.first_solved_at, t.course, 'v'
        FROM user_problem_progress g JOIN problems p ON p.id = g.problem_id JOIN topics t ON t.id = p.topic_id
        WHERE g.status = 'solved' AND g.first_solved_at >= {S}
        UNION ALL
        SELECT lp.user_id, lp.learned_at, t.course, 'l'
        FROM lesson_progress lp JOIN topics t ON t.id = lp.topic_id WHERE lp.learned_at >= {S}
        UNION ALL
        SELECT qa.user_id, qa.updated_at, t.course, 'q'
        FROM quiz_attempts qa JOIN quizzes q ON q.id = qa.quiz_id JOIN topics t ON t.id = q.topic_id
        WHERE qa.updated_at >= {S}
        UNION ALL
        SELECT e.user_id, e.enrolled_at, e.course, 'e' FROM course_enrollments e WHERE e.enrolled_at >= {S}
    ) x JOIN users u ON u.id = x.user_id
    WHERE {STUDENT}
    GROUP BY 1, 2, 3, 4
"""


async def _records(session: AsyncSession, tz: str) -> dict[str, Any]:
    """Every counted learner (with contact details for the admin) and their daily events per course."""
    now = dt.datetime.now(dt.timezone.utc)
    people = await _rows(
        session,
        f"""SELECT u.id, coalesce(nullif(btrim(u.full_name), ''), u.email) AS name, u.email, u.created_at,
                   u.full_name, u.display_name, u.last_login_at, u.plan, u.premium_until,
                   (SELECT max(a.at) FROM ({ACTIVITY}) a WHERE a.user_id = u.id AND a.at >= {S}) AS last_active
            FROM users u WHERE {STUDENT} ORDER BY u.created_at DESC""",
    )
    orders = await _rows(
        session,
        f"""SELECT o.user_id, (o.decided_at AT TIME ZONE CAST(:tz AS text))::date AS d, o.amount, o.months,
                   o.buyer_phone, o.buyer_occupation, o.buyer_goal
            FROM payment_orders o JOIN users u ON u.id = o.user_id
            WHERE {STUDENT} AND o.status = 'paid' AND o.decided_at >= {S} ORDER BY o.decided_at""",
        tz=tz,
    )
    index = {r.id: i for i, r in enumerate(people)}
    learners: list[dict[str, Any]] = []
    for i, r in enumerate(people):
        learners.append({
            "i": i, "name": r.name, "email": r.email,
            # Nickname the learner chose (None = not set), and the name other learners see on the site.
            "nickname": " ".join((r.display_name or "").split()) or None,
            "public_name": public_name(r.full_name, r.display_name, r.id),
            "joined_at": r.created_at.isoformat(),
            "last_login": r.last_login_at.isoformat() if r.last_login_at else None,
            "last_active": r.last_active.isoformat() if r.last_active else None,
            "premium": r.plan == "premium" and (r.premium_until is None or r.premium_until > now),
            "premium_until": r.premium_until.isoformat() if r.premium_until else None,
            "phone": None, "occupation": None, "goal": None, "paid": [],
        })
    for o in orders:
        row = learners[index[o.user_id]]
        row["paid"].append([o.d.isoformat(), int(o.amount), int(o.months)])
        row["phone"] = o.buyer_phone or row["phone"]
        row["occupation"] = o.buyer_occupation or row["occupation"]
        row["goal"] = o.buyer_goal or row["goal"]
    events = [
        [index[e.user_id], e.d.isoformat(), e.course, e.kind, int(e.n)]
        for e in await _rows(session, EVENTS_SQL, tz=tz)
        if e.user_id in index
    ]
    return {"learners": learners, "events": events}


async def dashboard(session: AsyncSession, period: str, tz: str, lang: str = "vi") -> dict[str, Any]:
    tz = safe_zone(tz)
    now = dt.datetime.now(dt.timezone.utc)
    days = PERIODS.get(period, 30)
    if period not in PERIODS:
        period = "30d"
    if days is None:
        since = DATA_START
        prev = None
    else:
        since = max(DATA_START, now - dt.timedelta(days=days))
        # Compare only with a full window that lies after the start date.
        prev = since - dt.timedelta(days=days) if since - dt.timedelta(days=days) >= DATA_START else None
    span = (now - since).days
    unit = "month" if span > 120 else "week" if span > 90 else "day"

    current = await _window_counts(session, since, now)
    previous = await _window_counts(session, prev, since) if prev else None
    totals = {
        "learners": int(await _one(session, f"SELECT count(*) FROM users u WHERE {STUDENT}")),
        "premium_active": int(
            await _one(
                session,
                f"SELECT count(*) FROM users u WHERE {STUDENT} AND u.plan = 'premium' "
                "AND (u.premium_until IS NULL OR u.premium_until > now())",
            )
        ),
        "active_7d": int(
            await _one(
                session,
                f"SELECT count(DISTINCT a.user_id) FROM ({ACTIVITY}) a JOIN users u ON u.id = a.user_id "
                f"WHERE {STUDENT} AND a.at >= now() - interval '7 days'",
            )
        ),
        "ever_active": int(
            await _one(
                session, f"SELECT count(DISTINCT a.user_id) FROM ({ACTIVITY}) a JOIN users u ON u.id = a.user_id WHERE {STUDENT}"
            )
        ),
    }
    recent = await _rows(session, f"SELECT {LEARNER_COLUMNS} FROM users u WHERE {STUDENT} ORDER BY u.created_at DESC LIMIT 12")
    top = await _rows(
        session,
        f"""SELECT {LEARNER_COLUMNS},
                   (SELECT count(*) FROM user_problem_progress g WHERE g.user_id = u.id AND g.status = 'solved'
                      AND g.first_solved_at >= CAST(:since AS timestamptz)) AS period_solved
            FROM users u WHERE {STUDENT}
            ORDER BY period_solved DESC, solved DESC, u.created_at LIMIT 8""",
        since=since,
    )
    return {
        "period": period,
        "since": since.isoformat(),
        "data_start": DATA_START.isoformat(),
        "unit": unit,
        "generated_at": now.isoformat(),
        "totals": totals,
        "current": current,
        "previous": previous,
        "participation": await _participation(session, since),
        "funnel": await _funnel(session, since),
        "series": await _series(session, since, unit, tz),
        "courses": await _courses(session, since),
        "hardest": await _hardest(session, lang),
        "records": await _records(session, tz),
        "recent": [_learner(r, now) for r in recent],
        "top": [_learner(r, now) for r in top if int(r.period_solved) > 0],
    }
