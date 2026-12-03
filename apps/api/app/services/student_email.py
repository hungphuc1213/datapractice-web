# apps/api/app/services/student_email.py
"""Student price (decision 2026-12-02): prove a school email with a 6-digit code (OTP) sent to it.

1. The domain must look like a school's: *.edu, *.edu.xx, *.ac.xx, or a domain listed in
   STUDENT_EMAIL_EXTRA_DOMAINS. Otherwise: 422 not_school_email.
2. A code valid for 60 seconds is emailed. A mailbox that no longer exists (a graduate's expired account)
   never receives it, so it cannot be verified either.
3. The verified email can be used for a Student order for 30 minutes.
Codes are stored as SHA-256 only; wrong guesses are limited per code and codes per hour.
"""

from __future__ import annotations

import datetime as dt
import hashlib
import re
import secrets
import uuid

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.config import Settings
from app.core.errors import ApiError
from app.models import StudentEmailOtp

EMAIL_RE = re.compile(r"^[^@\s]+@([a-z0-9-]+\.)+[a-z]{2,}$")
# school.edu, hcmus.edu.vn, student.uni.edu.au, ox.ac.uk, ...
SCHOOL_RE = re.compile(r"(^|\.)(edu|edu\.[a-z]{2}|ac\.[a-z]{2})$")


def normalize(email: str) -> str:
    return email.strip().lower()


def is_school_email(email: str, extra_domains: list[str] | tuple[str, ...] = ()) -> bool:
    email = normalize(email)
    if not EMAIL_RE.match(email):
        return False
    domain = email.rsplit("@", 1)[1]
    if SCHOOL_RE.search(domain):
        return True
    for extra in extra_domains:
        extra = extra.strip().lower().lstrip("@.")
        if extra and (domain == extra or domain.endswith("." + extra)):
            return True
    return False


def code_hash(email: str, code: str) -> str:
    return hashlib.sha256(f"{normalize(email)}:{code.strip()}".encode()).hexdigest()


def _now() -> dt.datetime:
    return dt.datetime.now(dt.UTC)


async def request_code(session: AsyncSession, settings: Settings, user_id: uuid.UUID, email: str) -> str:
    """New code for `email` (returned so the caller can email it). Raises on a non-school email or limits."""
    email = normalize(email)
    if not is_school_email(email, settings.student_email_extra_domains):
        raise ApiError(422, "not_school_email", "This is not a school email address")
    now = _now()
    last = await session.scalar(
        select(StudentEmailOtp)
        .where(StudentEmailOtp.user_id == user_id)
        .order_by(StudentEmailOtp.created_at.desc(), StudentEmailOtp.id.desc())
        .limit(1)
    )
    if last is not None and last.verified_at is None and last.expires_at > now:
        wait = int((last.expires_at - now).total_seconds()) + 1
        raise ApiError(429, "otp_wait", f"Wait {wait} seconds before asking for a new code")
    recent = await session.scalar(
        select(func.count())
        .select_from(StudentEmailOtp)
        .where(StudentEmailOtp.user_id == user_id, StudentEmailOtp.created_at > now - dt.timedelta(hours=1))
    )
    if (recent or 0) >= settings.student_otp_per_hour:
        raise ApiError(429, "otp_limit", "Too many codes requested. Try again later.")
    code = f"{secrets.randbelow(1_000_000):06d}"
    session.add(
        StudentEmailOtp(
            user_id=user_id,
            email=email,
            code_hash=code_hash(email, code),
            expires_at=now + dt.timedelta(seconds=settings.student_otp_ttl_sec),
        )
    )
    await session.commit()
    return code


async def verify_code(session: AsyncSession, settings: Settings, user_id: uuid.UUID, email: str, code: str) -> None:
    email = normalize(email)
    otp = await session.scalar(
        select(StudentEmailOtp)
        .where(StudentEmailOtp.user_id == user_id, StudentEmailOtp.email == email)
        .order_by(StudentEmailOtp.created_at.desc(), StudentEmailOtp.id.desc())
        .limit(1)
    )
    if otp is None:
        raise ApiError(404, "otp_missing", "Ask for a code first")
    if otp.verified_at is not None:
        return
    if otp.expires_at <= _now():
        raise ApiError(410, "otp_expired", "The code has expired. Ask for a new one.")
    if otp.attempts >= settings.student_otp_max_attempts:
        raise ApiError(429, "otp_locked", "Too many wrong codes. Ask for a new one.")
    if not secrets.compare_digest(otp.code_hash, code_hash(email, code)):
        otp.attempts += 1
        await session.commit()
        raise ApiError(422, "otp_invalid", "Wrong code")
    otp.verified_at = _now()
    await session.commit()


async def is_verified(session: AsyncSession, settings: Settings, user_id: uuid.UUID, email: str) -> bool:
    since = _now() - dt.timedelta(minutes=settings.student_verified_ttl_min)
    found = await session.scalar(
        select(StudentEmailOtp.id).where(
            StudentEmailOtp.user_id == user_id,
            StudentEmailOtp.email == normalize(email),
            StudentEmailOtp.verified_at.is_not(None),
            StudentEmailOtp.verified_at > since,
        )
    )
    return found is not None


def otp_email(code: str, ttl_sec: int) -> tuple[str, str, str]:
    """(subject, text, html). Vietnamese first: the Student price is for Vietnamese schools."""
    subject = f"Mã xác thực LYDATA: {code}"
    text = (
        f"Mã xác thực email sinh viên của bạn là: {code}\n"
        f"Mã có hiệu lực trong {ttl_sec} giây. Nếu bạn không yêu cầu, hãy bỏ qua email này.\n\n"
        f"Your LYDATA student email code is {code} (valid for {ttl_sec} seconds).\n"
    )
    html = f"""<!doctype html>
<html><body style="margin:0;background:#f5f5f4;font-family:Arial,Helvetica,sans-serif;color:#1c1917">
  <table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="padding:32px 12px">
    <tr><td align="center">
      <table role="presentation" width="440" cellpadding="0" cellspacing="0"
             style="max-width:440px;background:#ffffff;border:1px solid #e7e5e4;border-radius:16px;padding:28px">
        <tr><td>
          <h1 style="margin:0 0 12px;font-size:18px">Xác thực email sinh viên</h1>
          <p style="margin:0 0 16px;font-size:14px;line-height:1.6">Mã xác thực của bạn:</p>
          <p style="margin:0 0 16px;font-size:32px;font-weight:bold;letter-spacing:8px;color:#974c86">{code}</p>
          <p style="margin:0 0 8px;font-size:13px;color:#57534e">Mã có hiệu lực trong {ttl_sec} giây.</p>
          <p style="margin:0;font-size:12px;color:#78716c">Nếu bạn không yêu cầu, hãy bỏ qua email này.
            / Your code is valid for {ttl_sec} seconds.</p>
        </td></tr>
      </table>
    </td></tr>
  </table>
</body></html>"""
    return subject, text, html
