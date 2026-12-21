# apps/api/app/api/v1/community.py
"""Rankings and Discuss.

GET    /api/rankings?period=week|month|all&tz=      leaderboard (points for solved problems; guests too)
GET    /api/discuss/posts?category=&q=&limit=       posts, announcements pinned first
POST   /api/discuss/posts                           new post (announcements: admins only)
GET    /api/discuss/posts/{id}                      post + comments
POST   /api/discuss/posts/{id}/comments             new comment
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
)
from app.services.names import public_name
from app.services import community, notifications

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
    post_id = await community.create_post(session, user.id, body.category, title, text, body.problem_slug or None)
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
    if not body.body.strip():
        raise ApiError(422, "empty_comment", "Comment is empty")
    before = await community.get_post(session, post_id, user.id, user.role == "admin")
    if before is not None and before.locked:
        raise ApiError(403, "solve_first", "Solve this problem first to join its discussion")
    if await community.add_comment(session, post_id, user.id, body.body.strip()) is None:
        raise not_found("Post")
    owner, title = await community.post_owner(session, post_id)
    who = public_name(user.full_name, user.display_name, user.id)
    if owner is not None and owner != user.id:
        await notifications.notify(
            session, owner, "reply", f"{who} replied to “{title}”", body.body.strip(), f"/discuss/{post_id}"
        )
    if user.role != "admin":  # an admin who owns the post already got the reply notification above
        await notifications.notify_admins(
            session, f"{who} bình luận trong “{title}”", body.body, f"/discuss/{post_id}", skip=owner
        )
    await session.commit()
    post = await community.get_post(session, post_id, user.id, user.role == "admin")
    assert post is not None
    return post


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
