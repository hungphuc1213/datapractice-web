# apps/api/app/schemas/notifications.py
from __future__ import annotations

import datetime as dt
from typing import Literal

from pydantic import BaseModel


class NotificationOut(BaseModel):
    id: int
    kind: Literal["announcement", "reply", "system"]
    title: str
    body: str
    link: str | None
    created_at: dt.datetime
    read: bool


class NotificationList(BaseModel):
    items: list[NotificationOut]  # newest first
    unread: int
