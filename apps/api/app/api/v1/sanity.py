# apps/api/app/api/v1/sanity.py
"""Webhook của Sanity: lý thuyết / quiz / chủ đề vừa Publish -> cập nhật DB (architecture.md §12).

POST /api/internal/sanity/webhook  (Sanity gọi; kiểm chữ ký bằng SANITY_WEBHOOK_SECRET)
Tắt (404) khi CONTENT_SOURCE != "sanity" hoặc chưa khai báo secret.
"""

from __future__ import annotations

from fastapi import APIRouter, HTTPException, Request
from starlette.concurrency import run_in_threadpool

from app.core.config import get_settings
from app.services import sanity_content

router = APIRouter(tags=["internal"])


@router.post("/internal/sanity/webhook", include_in_schema=False)
async def sanity_webhook(request: Request) -> dict:
    settings = get_settings()
    if settings.content_source != "sanity" or not settings.sanity_webhook_secret:
        raise HTTPException(status_code=404, detail="Not found")
    body = await request.body()
    if not sanity_content.verify_signature(request.headers.get("sanity-webhook-signature"), body, settings.sanity_webhook_secret):
        raise HTTPException(status_code=401, detail="invalid signature")
    try:
        # Đồng bộ toàn bộ (~300 document, vài giây): đơn giản hơn xử lý từng document, và tự sửa
        # mọi lần webhook trước bị lỡ.
        report = await run_in_threadpool(sanity_content.sync_from_sanity, settings)
    except Exception as exc:  # noqa: BLE001 — Sanity retries on 5xx
        sanity_content.log.exception("sanity sync failed")
        raise HTTPException(status_code=502, detail=f"sync failed: {type(exc).__name__}") from exc
    return report.as_dict()
