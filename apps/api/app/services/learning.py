# apps/api/app/services/learning.py
"""Theory lessons ("I have learned this"), quizzes graded server-side, lesson comments. Plain SQL."""

from __future__ import annotations

import json
import random
import uuid
from collections.abc import Callable
from typing import Any

from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from app.schemas.community import Author, CommentOut, ReactionsOut
from app.schemas.learning import (
    Answer,
    LessonOut,
    OrderAnswer,
    QuizAttemptOut,
    QuizOut,
    QuizQuestionOut,
    QuizQuestionResult,
    QuizSummary,
)
from app.services import reactions
from app.services.catalog import loc
from app.services.names import public_name_sql

TOPIC_SQL = text(
    f"""
    SELECT t.id, t.slug, {loc("t.title", "t.title_vi")} AS title, t.course,
           {loc("t.lesson_md", "t.lesson_md_vi")} AS lesson_md, lp.learned_at
    FROM topics t
    LEFT JOIN lesson_progress lp ON lp.topic_id = t.id AND lp.user_id = :user_id
    WHERE t.slug = :slug AND t.is_published
    """
)

QUIZZES_SQL = text(
    f"""
    SELECT q.slug, {loc("q.title", "q.title_vi")} AS title, jsonb_array_length(q.questions) AS question_count,
           a.best_score, COALESCE(a.attempts, 0) AS attempts
    FROM quizzes q
    LEFT JOIN quiz_attempts a ON a.quiz_id = q.id AND a.user_id = :user_id
    WHERE q.topic_id = :topic_id AND q.is_published
    ORDER BY q.ord, q.slug
    """
)

COMMENTS_SQL = text(
    f"""
    SELECT c.id, c.user_id, c.parent_id, c.body, c.attachment, c.created_at,
           {public_name_sql('u')} AS author_name,
           u.role = 'admin' AS author_admin
    FROM lesson_comments c JOIN users u ON u.id = c.user_id
    WHERE c.topic_id = :topic_id
    ORDER BY c.created_at, c.id
    """
)

QUIZ_SQL = text(
    f"""
    SELECT q.id, q.slug, {loc("q.title", "q.title_vi")} AS title, q.questions,
           t.slug AS topic_slug, {loc("t.title", "t.title_vi")} AS topic_title, t.course,
           a.best_score, COALESCE(a.attempts, 0) AS attempts
    FROM quizzes q
    JOIN topics t ON t.id = q.topic_id AND t.is_published
    LEFT JOIN quiz_attempts a ON a.quiz_id = q.id AND a.user_id = :user_id
    WHERE q.slug = :slug AND q.is_published
    """
)

SAVE_ATTEMPT_SQL = text(
    """
    INSERT INTO quiz_attempts (user_id, quiz_id, best_score, last_score, attempts, updated_at)
    VALUES (:user_id, :quiz_id, :score, :score, 1, now())
    ON CONFLICT (user_id, quiz_id) DO UPDATE SET
        best_score = GREATEST(quiz_attempts.best_score, EXCLUDED.best_score),
        last_score = EXCLUDED.last_score,
        attempts = quiz_attempts.attempts + 1,
        updated_at = now()
    RETURNING best_score, attempts
    """
)


def _json(value: Any) -> Any:
    return json.loads(value) if isinstance(value, str) else value


def _comments(
    rows: Any, viewer: uuid.UUID | None, viewer_admin: bool, reacted: dict[int, ReactionsOut]
) -> list[CommentOut]:
    return [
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
        for c in rows
    ]


async def get_lesson(
    session: AsyncSession,
    slug: str,
    viewer: uuid.UUID | None,
    viewer_admin: bool,
    lang: str = "en",
    can_open: Callable[[str, str], bool] | None = None,
) -> LessonOut | None:
    """`can_open(topic_slug, course)` -> full lesson; otherwise "locked": title only, no lesson text, no comments
    (owner decision 2026-12-03: Free learners must not see Premium topics). None = full."""
    t = (await session.execute(TOPIC_SQL, {"slug": slug, "user_id": viewer, "lang": lang})).first()
    if t is None:
        return None
    full = can_open is None or can_open(t.slug, t.course)
    quizzes = (await session.execute(QUIZZES_SQL, {"topic_id": t.id, "user_id": viewer, "lang": lang})).all()
    comments = (await session.execute(COMMENTS_SQL, {"topic_id": t.id})).all() if full else []
    reacted = await reactions.summaries(session, "lesson_comment", [c.id for c in comments], viewer)
    return LessonOut(
        topic_slug=t.slug,
        topic_title=t.title,
        course=t.course,
        access="full" if full else "locked",
        lesson_md=t.lesson_md if full else "",
        learned=t.learned_at is not None,
        learned_at=t.learned_at,
        quizzes=[
            QuizSummary(
                slug=q.slug, title=q.title, question_count=q.question_count, best_score=q.best_score, attempts=q.attempts
            )
            for q in quizzes
        ],
        comments=_comments(comments, viewer, viewer_admin, reacted),
    )


async def topic_id(session: AsyncSession, slug: str) -> int | None:
    value = (
        await session.execute(text("SELECT id FROM topics WHERE slug = :slug AND is_published"), {"slug": slug})
    ).scalar()
    return None if value is None else int(value)


async def set_learned(session: AsyncSession, topic: int, user_id: uuid.UUID, learned: bool) -> None:
    if learned:
        await session.execute(
            text(
                "INSERT INTO lesson_progress (user_id, topic_id) VALUES (:u, :t) ON CONFLICT (user_id, topic_id) DO NOTHING"
            ),
            {"u": user_id, "t": topic},
        )
    else:
        await session.execute(text("DELETE FROM lesson_progress WHERE user_id = :u AND topic_id = :t"), {"u": user_id, "t": topic})
    await session.commit()


async def reply_target(session: AsyncSession, topic: int, comment_id: int) -> tuple[int, uuid.UUID] | None:
    """Comment being answered -> (first-level comment of its thread, its author). None: not a comment of this lesson."""
    row = (
        await session.execute(
            text("SELECT COALESCE(parent_id, id) AS root, user_id FROM lesson_comments WHERE id = :id AND topic_id = :t"),
            {"id": comment_id, "t": topic},
        )
    ).first()
    return (row.root, row.user_id) if row else None


async def comment_topic(session: AsyncSession, comment_id: int) -> tuple[str, str] | None:
    """(topic slug, course) of a comment."""
    row = (
        await session.execute(
            text(
                "SELECT t.slug, t.course FROM lesson_comments c JOIN topics t ON t.id = c.topic_id "
                "WHERE c.id = :id AND t.is_published"
            ),
            {"id": comment_id},
        )
    ).first()
    return (row.slug, row.course) if row else None


async def add_comment(
    session: AsyncSession,
    topic: int,
    user_id: uuid.UUID,
    body: str,
    attachment: str | None = None,
    parent_id: int | None = None,
) -> int:
    new_id = (
        await session.execute(
            text(
                "INSERT INTO lesson_comments (topic_id, user_id, body, attachment, parent_id) "
                "VALUES (:t, :u, :b, :a, :p) RETURNING id"
            ),
            {"t": topic, "u": user_id, "b": body, "a": attachment, "p": parent_id},
        )
    ).scalar_one()
    await session.commit()
    return int(new_id)


async def delete_comment(session: AsyncSession, comment_id: int, user_id: uuid.UUID, is_admin: bool) -> bool | None:
    """None = not found, False = not allowed, True = deleted."""
    owner = (
        await session.execute(text("SELECT user_id FROM lesson_comments WHERE id = :id"), {"id": comment_id})
    ).scalar()
    if owner is None:
        return None
    if not is_admin and owner != user_id:
        return False
    await session.execute(text("DELETE FROM lesson_comments WHERE id = :id"), {"id": comment_id})
    await session.commit()
    return True


def _localized(q: dict[str, Any], lang: str) -> tuple[str, list[str], str]:
    vi = lang == "vi"
    prompt = (q.get("prompt_vi") if vi else None) or q["prompt"]
    key = "items" if q.get("kind") == "order" else "options"
    base = q.get(key) or []
    alt = q.get(f"{key}_vi") or []
    options = alt if vi and len(alt) == len(base) else base
    explanation = (q.get("explanation_vi") if vi else None) or q["explanation"]
    return prompt, list(options), explanation


def order_permutation(quiz_slug: str, index: int, n: int) -> list[int]:
    """Shown position p holds original item perm[p]. Mirror of grader.lessons.order_permutation."""
    perm = list(range(n))
    random.Random(f"{quiz_slug}:{index}").shuffle(perm)
    if perm == list(range(n)):
        perm = perm[1:] + perm[:1]
    return perm


def choice_permutation(quiz_slug: str, index: int, n: int, user_id: uuid.UUID | str) -> list[int]:
    """Shown option p is original option perm[p]; stable per learner so a reload keeps the order (audit A3/C1).

    Grading maps the shown index back with perm, so the answer key's position never reaches the browser."""
    perm = list(range(n))
    random.Random(f"choice:{quiz_slug}:{index}:{user_id}").shuffle(perm)
    return perm


def _indent(item: str) -> int:
    return (len(item) - len(item.lstrip(" "))) // 4


def _grade_order(q: dict[str, Any], perm: list[int], chosen: OrderAnswer | None) -> bool:
    n = len(q["items"])
    if chosen is None or sorted(chosen.order) != list(range(n)):
        return False
    if [perm[p] for p in chosen.order] != list(range(n)):
        return False
    if q.get("code"):
        return chosen.indents is not None and list(chosen.indents) == [_indent(i) for i in q["items"]]
    return True


async def get_quiz(session: AsyncSession, slug: str, user_id: uuid.UUID, lang: str = "en") -> tuple[QuizOut, str] | None:
    """(quiz without answers, topic slug) or None."""
    r = (await session.execute(QUIZ_SQL, {"slug": slug, "user_id": user_id, "lang": lang})).first()
    if r is None:
        return None
    questions = []
    for i, q in enumerate(_json(r.questions)):
        prompt, options, _ = _localized(q, lang)
        alt = (q.get("image_alt_vi") if lang == "vi" else None) or q.get("image_alt") or ""
        picture = {"image": (q.get("image_vi") if lang == "vi" else None) or q.get("image") or "", "image_alt": alt}
        if q.get("kind") == "order":  # shuffled; code lines lose their indentation (the learner sets it)
            perm = order_permutation(r.slug, i, len(options))
            shown = [options[j].strip() if q.get("code") else options[j] for j in perm]
            questions.append(QuizQuestionOut(kind="order", prompt=prompt, options=shown, code=bool(q.get("code")), **picture))
            continue
        perm = choice_permutation(r.slug, i, len(options), user_id)
        questions.append(QuizQuestionOut(prompt=prompt, options=[options[j] for j in perm], **picture))  # answer key stays here
    quiz = QuizOut(
        slug=r.slug,
        title=r.title,
        topic_slug=r.topic_slug,
        topic_title=r.topic_title,
        course=r.course,
        questions=questions,
        best_score=r.best_score,
        attempts=r.attempts,
    )
    return quiz, r.topic_slug


def _grade_question(
    slug: str, i: int, q: dict[str, Any], chosen: Answer | None, user_id: uuid.UUID, lang: str
) -> QuizQuestionResult:
    """One graded question. Skipped (or wrong kind of answer): the answer and explanation stay hidden (audit A3)."""
    _, _, explanation = _localized(q, lang)
    skipped = QuizQuestionResult(correct=False, chosen=None, answer=None, explanation="")
    if q.get("kind") == "order":
        if not isinstance(chosen, OrderAnswer):
            return skipped
        perm = order_permutation(slug, i, len(q["items"]))
        return QuizQuestionResult(
            correct=_grade_order(q, perm, chosen),
            chosen=chosen,
            answer=[perm.index(j) for j in range(len(perm))],
            answer_indents=[_indent(x) for x in q["items"]] if q.get("code") else None,
            explanation=explanation,
        )
    n = len(q.get("options") or [])
    if not isinstance(chosen, int) or not 0 <= chosen < n:
        return skipped
    perm = choice_permutation(slug, i, n, user_id)
    return QuizQuestionResult(
        correct=perm[chosen] == q["answer"], chosen=chosen, answer=perm.index(q["answer"]), explanation=explanation
    )


async def grade_attempt(
    session: AsyncSession,
    slug: str,
    user_id: uuid.UUID,
    answers: list[Answer | None],
    lang: str = "en",
) -> QuizAttemptOut | None:
    r = (await session.execute(QUIZ_SQL, {"slug": slug, "user_id": user_id, "lang": lang})).first()
    if r is None:
        return None
    questions = _json(r.questions)
    results = [
        _grade_question(r.slug, i, q, answers[i] if i < len(answers) else None, user_id, lang)
        for i, q in enumerate(questions)
    ]
    correct = sum(x.correct for x in results)
    score = 100 * correct // len(questions)
    saved = (await session.execute(SAVE_ATTEMPT_SQL, {"user_id": user_id, "quiz_id": r.id, "score": score})).one()
    await session.commit()
    return QuizAttemptOut(
        score=score,
        correct_count=correct,
        total=len(questions),
        best_score=saved.best_score,
        attempts=saved.attempts,
        results=results,
    )
