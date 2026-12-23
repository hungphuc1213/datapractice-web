# apps/api/app/api/v1/learning.py
"""Theory lessons + quizzes (decision 2026-11-17).

GET    /api/topics/{slug}/lesson              lesson (learner language), "learned" flag, quizzes, comments
PUT    /api/topics/{slug}/lesson/learned      mark the lesson as learned  (DELETE: unmark)
POST   /api/topics/{slug}/lesson/comments     new comment
DELETE /api/lesson-comments/{id}              author or admin
PUT    /api/lesson-comments/{id}/reaction     set, change or remove (null) my reaction
GET    /api/quizzes/{slug}                    questions WITHOUT answers
POST   /api/quizzes/{slug}/attempts           grade server-side -> score + right answers + explanations
Access (audit A1, 2026-12-03; replaces decision 2026-11-26 "quizzes open to every learner"):
free topics: lesson for everyone, quizzes for every signed-in learner. Premium topics: guests and Free learners get
access="locked" (title only, no lesson text) and 403 premium_required on the quizzes; Premium / admins get all.
Lesson responses are per-viewer, so they carry Cache-Control: private, no-store.
"""

from __future__ import annotations

from fastapi import APIRouter, Response

from app.api.deps import CurrentUser, LangDep, OptionalUser, SessionDep, SettingsDep
from app.core.errors import ApiError, not_found
from app.schemas.community import CommentCreate, ReactionIn, ReactionsOut
from app.schemas.learning import LearnedOut, LessonOut, QuizAttemptIn, QuizAttemptOut, QuizOut
from app.services import learning, notifications, reactions
from app.services.access import can_open_topic
from app.services.names import public_name

PRIVATE = {"Cache-Control": "private, no-store", "Vary": "Cookie, Authorization, Accept-Language"}

router = APIRouter(tags=["learning"])


@router.get("/topics/{slug}/lesson", response_model=LessonOut)
async def get_lesson(
    slug: str, user: OptionalUser, session: SessionDep, settings: SettingsDep, lang: LangDep, response: Response
) -> LessonOut:
    """Free topics: the whole lesson, guests included (marketing). Premium topics: locked unless Premium."""
    response.headers.update(PRIVATE)
    lesson = await learning.get_lesson(
        session,
        slug,
        user.id if user else None,
        bool(user and user.role == "admin"),
        lang,
        can_open=lambda topic, course: can_open_topic(user, topic, settings, course),
    )
    if lesson is None:
        raise not_found("Topic")
    return lesson


@router.put("/topics/{slug}/lesson/learned", response_model=LearnedOut)
async def mark_learned(slug: str, user: CurrentUser, session: SessionDep) -> LearnedOut:
    topic = await learning.topic_id(session, slug)
    if topic is None:
        raise not_found("Topic")
    await learning.set_learned(session, topic, user.id, True)
    return LearnedOut(learned=True)


@router.delete("/topics/{slug}/lesson/learned", response_model=LearnedOut)
async def unmark_learned(slug: str, user: CurrentUser, session: SessionDep) -> LearnedOut:
    topic = await learning.topic_id(session, slug)
    if topic is None:
        raise not_found("Topic")
    await learning.set_learned(session, topic, user.id, False)
    return LearnedOut(learned=False)


@router.post("/topics/{slug}/lesson/comments", status_code=201, response_model=LessonOut)
async def add_comment(
    slug: str, body: CommentCreate, user: CurrentUser, session: SessionDep, settings: SettingsDep, lang: LangDep
) -> LessonOut:
    text_ = body.body.strip()
    if not text_ and not body.attachment:
        raise ApiError(422, "empty_comment", "Comment is empty")
    topic = await learning.topic_id(session, slug)
    if topic is None:
        raise not_found("Topic")
    parent = answered = None
    if body.parent_id is not None:
        target = await learning.reply_target(session, topic, body.parent_id)
        if target is None:
            raise not_found("Comment")
        parent, answered = target
    comment_id = await learning.add_comment(session, topic, user.id, text_, body.attachment, parent)
    lesson = await learning.get_lesson(
        session, slug, user.id, user.role == "admin", lang,
        can_open=lambda topic, course: can_open_topic(user, topic, settings, course),
    )
    assert lesson is not None
    who = public_name(user.full_name, user.display_name, user.id)
    preview = notifications.preview(text_, body.attachment)
    link = f"/lessons/{slug}#comment-{comment_id}"
    told = {user.id}
    if answered is not None and answered not in told:
        title = f"{who} đã phản hồi bình luận của bạn trong bài học “{lesson.topic_title}”"
        await notifications.notify(session, answered, "reply", title, preview, link)
        told.add(answered)
    if user.role != "admin":
        await notifications.notify_admins(
            session, f"{who} bình luận trong bài học “{lesson.topic_title}”", preview, f"/lessons/{slug}", skip=told
        )
    await session.commit()
    return lesson


@router.delete("/lesson-comments/{comment_id}", status_code=204)
async def delete_comment(comment_id: int, user: CurrentUser, session: SessionDep) -> Response:
    result = await learning.delete_comment(session, comment_id, user.id, user.role == "admin")
    if result is None:
        raise not_found("Comment")
    if result is False:
        raise ApiError(403, "forbidden", "You can only delete your own comments")
    return Response(status_code=204)


@router.put("/lesson-comments/{comment_id}/reaction", response_model=ReactionsOut)
async def react_comment(
    comment_id: int, body: ReactionIn, user: CurrentUser, session: SessionDep, settings: SettingsDep
) -> ReactionsOut:
    found = await learning.comment_topic(session, comment_id)
    if found is None:
        raise not_found("Comment")
    if not can_open_topic(user, found[0], settings, found[1]):
        raise ApiError(403, "premium_required", "This lesson is part of Premium. Upgrade to unlock it.")
    return await reactions.react(session, "lesson_comment", comment_id, user.id, body.kind)


@router.get("/quizzes/{slug}", response_model=QuizOut)
async def get_quiz(slug: str, user: CurrentUser, session: SessionDep, settings: SettingsDep, lang: LangDep) -> QuizOut:
    found = await learning.get_quiz(session, slug, user.id, lang)
    if found is None:
        raise not_found("Quiz")
    quiz, topic_slug = found
    _require_quiz_access(user, topic_slug, quiz.course, settings)
    return quiz


def _require_quiz_access(user: CurrentUser, topic_slug: str, course: str, settings: SettingsDep) -> None:
    if not can_open_topic(user, topic_slug, settings, course):
        raise ApiError(403, "premium_required", "This quiz is part of Premium. Upgrade to unlock it.")


@router.post("/quizzes/{slug}/attempts", response_model=QuizAttemptOut)
async def attempt_quiz(
    slug: str, body: QuizAttemptIn, user: CurrentUser, session: SessionDep, settings: SettingsDep, lang: LangDep
) -> QuizAttemptOut:
    found = await learning.get_quiz(session, slug, user.id, lang)
    if found is None:
        raise not_found("Quiz")
    _require_quiz_access(user, found[1], found[0].course, settings)
    result = await learning.grade_attempt(session, slug, user.id, body.answers, lang)
    assert result is not None
    return result
