# apps/api/app/services/community.py
"""Rankings (points for solved problems) and the Discuss board. Plain SQL via sqlalchemy.text."""

from __future__ import annotations

import datetime as dt
import uuid

from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from app.services import reactions
from app.services.names import public_name_sql
from app.schemas.community import Author, CommentOut, LinkedProblem, PostListItem, PostOut, RankingEntry

# Points for each solved problem, counted once, at the moment it was first solved.
POINTS = {"easy": 10, "medium": 20, "hard": 30}
# Opening the official solution BEFORE solving a problem cuts its points by this share (decision 2026-11-27):
# the easier the problem, the bigger the cut (easy 10 -> 3, medium 20 -> 10, hard 30 -> 21).
REVEAL_PENALTY_PCT = {"easy": 70, "medium": 50, "hard": 30}
POINTS_AFTER_REVEAL = {d: round(p * (100 - REVEAL_PENALTY_PCT[d]) / 100) for d, p in POINTS.items()}
TOP_N = 100
NAME = public_name_sql("u")

# Learners are shown by their public name only (never the full name or the email). Admin accounts are not ranked.
# Order (audit B5 / owner request 2026-12-03): points, then fewer submits in the period, then less total solve time,
# then who reached the score first (earliest last first-solve). Every learner gets a distinct rank: no "-" / shared ranks.
RANKINGS_SQL = text(
    f"""
    WITH scored AS (
        SELECT u.id AS user_id,
               {NAME} AS name,
               SUM(CASE WHEN r.user_id IS NULL THEN
                          CASE p.difficulty WHEN 'easy' THEN CAST(:easy AS integer)
                                            WHEN 'medium' THEN CAST(:medium AS integer) ELSE CAST(:hard AS integer) END
                        ELSE
                          CASE p.difficulty WHEN 'easy' THEN CAST(:easy_r AS integer)
                                            WHEN 'medium' THEN CAST(:medium_r AS integer) ELSE CAST(:hard_r AS integer) END
                        END) AS points,
               COUNT(*) AS solved,
               COUNT(r.user_id) AS revealed,
               MAX(g.first_solved_at) AS last_solved_at,
               SUM(t.solve_ms) AS total_ms,
               (SELECT count(*) FROM submissions s
                 WHERE s.user_id = u.id AND s.mode = 'submit'
                   AND (CAST(:since AS timestamptz) IS NULL OR s.created_at >= CAST(:since AS timestamptz))) AS submits
        FROM user_problem_progress g
        JOIN users u ON u.id = g.user_id AND u.is_active AND u.role = 'student'
        JOIN problems p ON p.id = g.problem_id
        LEFT JOIN problem_timers t ON t.user_id = g.user_id AND t.problem_id = g.problem_id
        LEFT JOIN solution_reveals r ON r.user_id = g.user_id AND r.problem_id = g.problem_id
        WHERE g.status = 'solved'
          AND (CAST(:since AS timestamptz) IS NULL OR g.first_solved_at >= CAST(:since AS timestamptz))
        GROUP BY u.id
    )
    SELECT user_id, name, points, solved, revealed, total_ms, submits, last_solved_at,
           ROW_NUMBER() OVER (ORDER BY points DESC, submits ASC, total_ms ASC NULLS LAST, last_solved_at ASC, user_id) AS rank
    FROM scored
    ORDER BY rank
    """
)

ACTIVE_LEARNERS_SQL = text("SELECT count(*) FROM users WHERE is_active AND role = 'student'")


def period_start(period: str, now_local: dt.datetime) -> dt.datetime | None:
    """Monday 00:00 of this week / day 1 00:00 of this month, in the learner's zone."""
    midnight = now_local.replace(hour=0, minute=0, second=0, microsecond=0)
    if period == "week":
        return midnight - dt.timedelta(days=midnight.weekday())
    if period == "month":
        return midnight.replace(day=1)
    return None


async def rankings(
    session: AsyncSession, me: uuid.UUID | None, since: dt.datetime | None
) -> tuple[list[RankingEntry], RankingEntry | None, int, int]:
    reveal = {f"{d}_r": p for d, p in POINTS_AFTER_REVEAL.items()}
    rows = (await session.execute(RANKINGS_SQL, {**POINTS, **reveal, "since": since})).all()
    entries: list[RankingEntry] = []
    mine: RankingEntry | None = None
    for i, r in enumerate(rows):
        entry = RankingEntry(
            rank=r.rank,
            name=r.name,
            points=int(r.points),
            solved=r.solved,
            total_ms=None if r.total_ms is None else int(r.total_ms),
            submits=int(r.submits),
            revealed=int(r.revealed),
            last_solved_at=r.last_solved_at,
            is_me=r.user_id == me,
        )
        if i < TOP_N:
            entries.append(entry)
        if entry.is_me:
            mine = entry
    total = int((await session.execute(ACTIVE_LEARNERS_SQL)).scalar_one())
    return entries, mine, total, len(rows)


# ---------------------------------------------------------------- Discuss

# discuss_posts.problem_slug holds a problem slug (post started from a problem page) or a TOPIC slug (topic picker).
# The problem a post is about: that problem, else the problem of the chosen topic whose slug is written in the title
# ("Testcase 02 - sql-204-clean-driver-profiles"). No row = the post is about a whole topic: nothing to solve first.
LINKED_PROBLEM_JOIN = """
    LEFT JOIN LATERAL (
        SELECT p.slug AS linked_slug, t.slug AS linked_topic
        FROM problems p JOIN topics t ON t.id = p.topic_id AND t.is_published
        WHERE p.is_published
          AND (p.slug = d.problem_slug OR (t.slug = d.problem_slug AND strpos(lower(d.title), p.slug) > 0))
        ORDER BY (p.slug = d.problem_slug) DESC, length(p.slug) DESC
        LIMIT 1
    ) lp ON true
"""

POSTS_SQL = text(
    f"""
    SELECT d.id, d.user_id, d.category, d.title, left(regexp_replace(d.body, '\\s+', ' ', 'g'), 180) AS excerpt,
           d.problem_slug, lp.linked_slug, d.created_at,
           {NAME} AS author_name,
           u.role = 'admin' AS author_admin,
           count(c.id) AS comment_count,
           GREATEST(d.created_at, COALESCE(max(c.created_at), d.created_at)) AS last_activity_at
    FROM discuss_posts d
    JOIN users u ON u.id = d.user_id
    {LINKED_PROBLEM_JOIN}
    LEFT JOIN discuss_comments c ON c.post_id = d.id
    WHERE (CAST(:category AS text) IS NULL OR d.category = CAST(:category AS text))
      AND (CAST(:q AS text) IS NULL OR d.title ILIKE '%' || CAST(:q AS text) || '%'
           OR d.body ILIKE '%' || CAST(:q AS text) || '%')
    GROUP BY d.id, u.id, lp.linked_slug
    ORDER BY (d.category = 'announcement') DESC, last_activity_at DESC, d.id DESC
    LIMIT :limit
    """
)

COUNTS_SQL = text("SELECT category, count(*) AS n FROM discuss_posts GROUP BY category")

POST_SQL = text(
    f"""
    SELECT d.id, d.user_id, d.category, d.title, d.body, d.attachment, d.problem_slug, lp.linked_slug, lp.linked_topic, d.created_at,
           {NAME} AS author_name,
           u.role = 'admin' AS author_admin
    FROM discuss_posts d JOIN users u ON u.id = d.user_id
    {LINKED_PROBLEM_JOIN}
    WHERE d.id = :id
    """
)

COMMENTS_SQL = text(
    f"""
    SELECT c.id, c.user_id, c.parent_id, c.body, c.attachment, c.created_at,
           {NAME} AS author_name,
           u.role = 'admin' AS author_admin
    FROM discuss_comments c JOIN users u ON u.id = c.user_id
    WHERE c.post_id = :id
    ORDER BY c.created_at, c.id
    """
)

INSERT_POST_SQL = text(
    """
    INSERT INTO discuss_posts (user_id, category, title, body, problem_slug, attachment)
    VALUES (:user_id, :category, :title, :body, :problem_slug, :attachment)
    RETURNING id
    """
)

INSERT_COMMENT_SQL = text(
    """
    INSERT INTO discuss_comments (post_id, user_id, body, attachment, parent_id)
    SELECT CAST(:post_id AS bigint), CAST(:user_id AS uuid), CAST(:body AS text), CAST(:attachment AS text),
           CAST(:parent_id AS bigint)
    WHERE EXISTS (SELECT 1 FROM discuss_posts WHERE id = CAST(:post_id AS bigint))
    RETURNING id
    """
)


SOLVED_SLUGS_SQL = text(
    """
    SELECT p.slug FROM user_problem_progress g JOIN problems p ON p.id = g.problem_id
    WHERE g.user_id = :user_id AND g.status = 'solved'
    """
)


async def solved_slugs(session: AsyncSession, viewer: uuid.UUID | None) -> set[str]:
    if viewer is None:
        return set()
    return {r.slug for r in (await session.execute(SOLVED_SLUGS_SQL, {"user_id": viewer})).all()}


def spoiler_locked(
    category: str, linked_slug: str | None, author: uuid.UUID, viewer: uuid.UUID | None, viewer_admin: bool, solved: set[str]
) -> bool:
    """Problem threads (solutions, hints) open only after the viewer solved that problem (owner request 2026-12-03).

    `linked_slug`: the problem the post is about, None for a post about a whole topic (never locked: it could never open).
    The author and admins always see them."""
    if category != "problem" or not linked_slug or viewer_admin:
        return False
    if viewer is not None and author == viewer:
        return False
    return linked_slug not in solved


async def list_posts(
    session: AsyncSession,
    category: str | None,
    q: str | None,
    limit: int,
    viewer: uuid.UUID | None = None,
    viewer_admin: bool = False,
) -> list[PostListItem]:
    rows = (await session.execute(POSTS_SQL, {"category": category, "q": q, "limit": limit})).all()
    solved = await solved_slugs(session, viewer)
    reacted = await reactions.summaries(session, "post", [r.id for r in rows], viewer)
    out: list[PostListItem] = []
    for r in rows:
        locked = spoiler_locked(r.category, r.linked_slug, r.user_id, viewer, viewer_admin, solved)
        out.append(
            PostListItem(
            id=r.id,
            category=r.category,
            title=r.title,
            excerpt="" if locked else r.excerpt,
            locked=locked,
            problem_slug=r.problem_slug,
            author=Author(name=r.author_name, is_admin=r.author_admin),
            created_at=r.created_at,
            comment_count=r.comment_count,
            reactions=reacted[r.id],
            last_activity_at=r.last_activity_at,
            )
        )
    return out


async def counts(session: AsyncSession) -> dict[str, int]:
    out = {"all": 0, "announcement": 0, "bug": 0, "idea": 0, "problem": 0}
    for r in (await session.execute(COUNTS_SQL)).all():
        out[r.category] = r.n
        out["all"] += r.n
    return out


async def get_post(session: AsyncSession, post_id: int, viewer: uuid.UUID | None, viewer_admin: bool) -> PostOut | None:
    row = (await session.execute(POST_SQL, {"id": post_id})).first()
    if row is None:
        return None
    locked = spoiler_locked(
        row.category, row.linked_slug, row.user_id, viewer, viewer_admin, await solved_slugs(session, viewer)
    )
    comments = [] if locked else (await session.execute(COMMENTS_SQL, {"id": post_id})).all()
    reacted = await reactions.summaries(session, "comment", [c.id for c in comments], viewer)
    return PostOut(
        id=row.id,
        category=row.category,
        title=row.title,
        body="" if locked else row.body,
        attachment=None if locked else row.attachment,
        reactions=(await reactions.summaries(session, "post", [post_id], viewer))[post_id],
        locked=locked,
        problem_slug=row.problem_slug,
        problem=LinkedProblem(slug=row.linked_slug, topic_slug=row.linked_topic) if row.linked_slug else None,
        author=Author(name=row.author_name, is_admin=row.author_admin),
        created_at=row.created_at,
        can_delete=viewer_admin or (viewer is not None and row.user_id == viewer),
        comments=[
            CommentOut(
                id=c.id,
                parent_id=c.parent_id,
                body=c.body,
                attachment=c.attachment,
                reactions=reacted[c.id],
                author=Author(name=c.author_name, is_admin=c.author_admin),
                created_at=c.created_at,
                can_delete=viewer_admin or (viewer is not None and c.user_id == viewer),
            )
            for c in comments
        ],
    )


async def post_owner(session: AsyncSession, post_id: int) -> tuple[uuid.UUID | None, str]:
    row = (
        await session.execute(text("SELECT user_id, title FROM discuss_posts WHERE id = :id"), {"id": post_id})
    ).first()
    return (row.user_id, row.title) if row else (None, "")


async def create_post(
    session: AsyncSession,
    user_id: uuid.UUID,
    category: str,
    title: str,
    body: str,
    problem_slug: str | None,
    attachment: str | None = None,
) -> int:
    new_id = (
        await session.execute(
            INSERT_POST_SQL,
            {
                "user_id": user_id,
                "category": category,
                "title": title,
                "body": body,
                "problem_slug": problem_slug,
                "attachment": attachment,
            },
        )
    ).scalar_one()
    await session.commit()
    return int(new_id)


async def reply_target(session: AsyncSession, post_id: int, comment_id: int) -> tuple[int, uuid.UUID] | None:
    """Comment being answered -> (first-level comment of its thread, its author). None: not a comment of this post."""
    row = (
        await session.execute(
            text(
                "SELECT COALESCE(parent_id, id) AS root, user_id FROM discuss_comments WHERE id = :id AND post_id = :post_id"
            ),
            {"id": comment_id, "post_id": post_id},
        )
    ).first()
    return (row.root, row.user_id) if row else None


async def comment_post(session: AsyncSession, comment_id: int) -> int | None:
    return (
        await session.execute(text("SELECT post_id FROM discuss_comments WHERE id = :id"), {"id": comment_id})
    ).scalar()


async def add_comment(
    session: AsyncSession,
    post_id: int,
    user_id: uuid.UUID,
    body: str,
    attachment: str | None = None,
    parent_id: int | None = None,
) -> int | None:
    new_id = (
        await session.execute(
            INSERT_COMMENT_SQL,
            {"post_id": post_id, "user_id": user_id, "body": body, "attachment": attachment, "parent_id": parent_id},
        )
    ).scalar_one_or_none()
    await session.commit()
    return None if new_id is None else int(new_id)


async def delete_post(session: AsyncSession, post_id: int, user_id: uuid.UUID, is_admin: bool) -> bool | None:
    """None = not found, False = not allowed, True = deleted."""
    owner = (await session.execute(text("SELECT user_id FROM discuss_posts WHERE id = :id"), {"id": post_id})).scalar()
    if owner is None:
        return None
    if not is_admin and owner != user_id:
        return False
    await session.execute(text("DELETE FROM discuss_posts WHERE id = :id"), {"id": post_id})
    await session.commit()
    return True


async def delete_comment(session: AsyncSession, comment_id: int, user_id: uuid.UUID, is_admin: bool) -> bool | None:
    owner = (
        await session.execute(text("SELECT user_id FROM discuss_comments WHERE id = :id"), {"id": comment_id})
    ).scalar()
    if owner is None:
        return None
    if not is_admin and owner != user_id:
        return False
    await session.execute(text("DELETE FROM discuss_comments WHERE id = :id"), {"id": comment_id})
    await session.commit()
    return True
