# apps/api/app/api/v1/community.py
"""Rankings and Discuss.

GET    /api/rankings?period=week|month|all&tz=      leaderboard (points for solved problems; guests too)
GET    /api/discuss/posts?category=&q=&limit=       posts, announcements pinned first
POST   /api/discuss/posts                           new post (announcements: admins only)
GET    /api/discuss/posts/{id}                      post + comments
POST   /api/discuss/posts/{id}/comments             new comment (parent_id: a reply), text and/or a sticker
PUT    /api/discuss/posts/{id}/reaction | /comments/{id}/reaction   set, change or remove (null) my reaction
DELETE /api/discuss/posts/{id} | /comments/{id}     author or admin
"""

from __future__ import annotations

import datetime as dt
from typing import Annotated
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

from fastapi import APIRouter, Query, Response

from app.api.deps import CurrentUser, OptionalUser, SessionDep
from app.core.errors import ApiError, not_found
from app.schemas.community import (
    Category,
    CommentCreate,
    Period,
    PostCreate,
    PostList,
    PostOut,
    RankingsOut,
    ReactionIn,
    ReactionsOut,
)
from app.services.names import public_name
from app.services import community, notifications, reactions

router = APIRouter(tags=["community"])


@router.get("/rankings", response_model=RankingsOut)
async def get_rankings(
    user: OptionalUser,
    session: SessionDep,
    period: Period = "week",
    tz: Annotated[str, Query(max_length=64)] = "UTC",
) -> RankingsOut:
    try:
        zone = ZoneInfo(tz)
    except (ZoneInfoNotFoundError, ValueError) as exc:
        raise ApiError(422, "invalid_timezone", f"Unknown time zone: {tz}") from exc
    since = community.period_start(period, dt.datetime.now(zone))
    entries, me, total, ranked = await community.rankings(session, user.id if user else None, since)
    return RankingsOut(
        period=period,
        since=since,
        total_learners=total,
        ranked_learners=ranked,
        points_rule=community.POINTS,
        entries=entries,
        me=me,
    )


@router.get("/discuss/posts", response_model=PostList)
async def list_posts(
    user: OptionalUser,
    session: SessionDep,
    category: Category | None = None,
    q: Annotated[str | None, Query(max_length=100)] = None,
    limit: Annotated[int, Query(ge=1, le=100)] = 50,
) -> PostList:
    items = await community.list_posts(
        session, category, (q or "").strip() or None, limit, user.id if user else None, bool(user and user.role == "admin")
    )
    return PostList(items=items, counts=await community.counts(session))


@router.post("/discuss/posts", status_code=201, response_model=PostOut)
async def create_post(body: PostCreate, user: CurrentUser, session: SessionDep) -> PostOut:
    if body.category == "announcement" and user.role != "admin":
        raise ApiError(403, "admins_only", "Only instructors can post announcements")
    title, text = body.title.strip(), body.body.strip()
    if len(title) < 3 or not text:
        raise ApiError(422, "empty_post", "Title and message are required")
    post_id = await community.create_post(session, user.id, body.category, title, text, body.problem_slug or None, body.attachment)
    if body.category == "announcement":
        await notifications.broadcast_announcement(session, user.id, title, text, f"/discuss/{post_id}")
        await session.commit()
    elif user.role != "admin":
        who = public_name(user.full_name, user.display_name, user.id)
        await notifications.notify_admins(session, f"{who} đăng thảo luận mới: “{title}”", text, f"/discuss/{post_id}")
        await session.commit()
    post = await community.get_post(session, post_id, user.id, user.role == "admin")
    assert post is not None
    return post


@router.get("/discuss/posts/{post_id}", response_model=PostOut)
async def get_post(post_id: int, user: OptionalUser, session: SessionDep) -> PostOut:
    post = await community.get_post(session, post_id, user.id if user else None, bool(user and user.role == "admin"))
    if post is None:
        raise not_found("Post")
    return post


@router.post("/discuss/posts/{post_id}/comments", status_code=201, response_model=PostOut)
async def add_comment(post_id: int, body: CommentCreate, user: CurrentUser, session: SessionDep) -> PostOut:
    text = body.body.strip()
    if not text and not body.attachment:
        raise ApiError(422, "empty_comment", "Comment is empty")
    before = await community.get_post(session, post_id, user.id, user.role == "admin")
    if before is not None and before.locked:
        raise ApiError(403, "solve_first", "Solve this problem first to join its discussion")
    parent = answered = None
    if body.parent_id is not None:
        target = await community.reply_target(session, post_id, body.parent_id)
        if target is None:
            raise not_found("Comment")
        parent, answered = target
    comment_id = await community.add_comment(session, post_id, user.id, text, body.attachment, parent)
    if comment_id is None:
        raise not_found("Post")
    preview = notifications.preview(text, body.attachment)
    owner, title = await community.post_owner(session, post_id)
    who = public_name(user.full_name, user.display_name, user.id)
    told = {user.id}
    if answered is not None and answered not in told:
        await notifications.notify(
            session,
            answered,
            "reply",
            f"{who} đã phản hồi bình luận của bạn trong “{title}”",
            preview,
            f"/discuss/{post_id}#comment-{comment_id}",
        )
        told.add(answered)
    if owner is not None and owner not in told:
        await notifications.notify(
            session, owner, "reply", f"{who} đã bình luận trong bài viết “{title}” của bạn", preview, f"/discuss/{post_id}"
        )
        told.add(owner)
    if user.role != "admin":  # an admin who was answered above is not told twice
        await notifications.notify_admins(
            session, f"{who} bình luận trong “{title}”", preview, f"/discuss/{post_id}", skip=told
        )
    await session.commit()
    post = await community.get_post(session, post_id, user.id, user.role == "admin")
    assert post is not None
    return post


async def _open_post(session: SessionDep, post_id: int | None, user: CurrentUser, what: str) -> int:
    """The post, when this learner may read it (a locked problem thread cannot be reacted to)."""
    post = None if post_id is None else await community.get_post(session, post_id, user.id, user.role == "admin")
    if post is None:
        raise not_found(what)
    if post.locked:
        raise ApiError(403, "solve_first", "Solve this problem first to join its discussion")
    return post.id


@router.put("/discuss/posts/{post_id}/reaction", response_model=ReactionsOut)
async def react_post(post_id: int, body: ReactionIn, user: CurrentUser, session: SessionDep) -> ReactionsOut:
    await _open_post(session, post_id, user, "Post")
    return await reactions.react(session, "post", post_id, user.id, body.kind)


@router.put("/discuss/comments/{comment_id}/reaction", response_model=ReactionsOut)
async def react_comment(comment_id: int, body: ReactionIn, user: CurrentUser, session: SessionDep) -> ReactionsOut:
    await _open_post(session, await community.comment_post(session, comment_id), user, "Comment")
    return await reactions.react(session, "comment", comment_id, user.id, body.kind)


@router.delete("/discuss/posts/{post_id}", status_code=204)
async def delete_post(post_id: int, user: CurrentUser, session: SessionDep) -> Response:
    result = await community.delete_post(session, post_id, user.id, user.role == "admin")
    if result is None:
        raise not_found("Post")
    if result is False:
        raise ApiError(403, "forbidden", "You can only delete your own posts")
    return Response(status_code=204)


@router.delete("/discuss/comments/{comment_id}", status_code=204)
async def delete_comment(comment_id: int, user: CurrentUser, session: SessionDep) -> Response:
    result = await community.delete_comment(session, comment_id, user.id, user.role == "admin")
    if result is None:
        raise not_found("Comment")
    if result is False:
        raise ApiError(403, "forbidden", "You can only delete your own comments")
    return Response(status_code=204)
