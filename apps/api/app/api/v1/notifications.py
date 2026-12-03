# apps/api/app/api/v1/notifications.py
"""GET /api/notifications, POST /api/notifications/read-all, POST /api/notifications/{id}/read."""

from __future__ import annotations

from fastapi import APIRouter, Response

from app.api.deps import CurrentUser, SessionDep
from app.core.errors import not_found
from app.schemas.notifications import NotificationList
from app.services import notifications

router = APIRouter(prefix="/notifications", tags=["notifications"])


@router.get("", response_model=NotificationList)
async def list_notifications(user: CurrentUser, session: SessionDep) -> NotificationList:
    items, unread = await notifications.list_for_user(session, user.id)
    return NotificationList(items=items, unread=unread)


@router.post("/read-all", status_code=204)
async def read_all(user: CurrentUser, session: SessionDep) -> Response:
    await notifications.mark_all_read(session, user.id)
    return Response(status_code=204)


@router.post("/{notification_id}/read", status_code=204)
async def read_one(notification_id: int, user: CurrentUser, session: SessionDep) -> Response:
    if not await notifications.mark_read(session, user.id, notification_id):
        raise not_found("Notification")
    return Response(status_code=204)
