# apps/api/app/services/sheets.py
"""Premium orders mirrored to a Google Sheet (decision 2026-12-02), like Google Form responses.

Every order event (created, transferred, paid, rejected, cancelled) is POSTed as JSON to a Google Apps
Script web app (GOOGLE_SHEET_WEBHOOK_URL); the script keeps one row per order code and updates its status.
Script and setup: docs/google-sheet-orders.md. Runs after the response (FastAPI background task) and never
fails the request: an unreachable Google is only logged.
"""

from __future__ import annotations

import datetime as dt
import logging
from typing import Any

import httpx

from app.core.config import Settings
from app.models import PaymentOrder, User

log = logging.getLogger(__name__)
VN = dt.timezone(dt.timedelta(hours=7))


def _fmt(when: dt.datetime | None) -> str:
    return when.astimezone(VN).strftime("%d/%m/%Y %H:%M:%S") if when else ""


def cell(value: str | None) -> str:
    """Learner text as a plain cell: a leading = + - @ (or tab / CR) would make Google Sheets run it as a
    formula, e.g. =IMPORTXML(...) leaking data (formula injection). A leading apostrophe keeps it text."""
    text = value or ""
    return "'" + text if text[:1] in ("=", "+", "-", "@", "\t", "\r") else text


def payload(event: str, order: PaymentOrder, user: User | None, secret: str | None) -> dict[str, Any]:
    return {
        "secret": secret or "",
        "event": event,
        "code": order.code,
        "created_at": _fmt(order.created_at),
        "status": order.status,
        "audience": order.audience,
        "months": order.months,
        "amount": order.amount,
        "bank": order.bank_code,
        "full_name": cell(order.buyer_name),
        "email": cell(order.buyer_email),
        "phone": order.buyer_phone or "",  # the script stores it with a leading apostrophe (keeps the 0)
        "occupation": cell(order.buyer_occupation),
        "goal": cell(order.buyer_goal),
        "student_email": cell(order.student_proof),
        "account_email": user.email if user else "",
        "transferred_at": _fmt(order.transferred_at),
        "decided_at": _fmt(order.decided_at),
        "note": cell(order.note),
    }


async def push(settings: Settings, data: dict[str, Any]) -> None:
    url = settings.google_sheet_webhook_url
    if not url:
        return
    try:
        # Apps Script answers with a 302 to googleusercontent.com: follow it to read the script's reply.
        async with httpx.AsyncClient(timeout=15, follow_redirects=True) as client:
            r = await client.post(url, json=data)
        if r.status_code >= 400:
            log.warning("Google Sheet webhook answered %s for order %s", r.status_code, data.get("code"))
    except httpx.HTTPError as exc:
        log.warning("Google Sheet webhook failed for order %s: %s", data.get("code"), exc)
