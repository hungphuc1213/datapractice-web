# apps/api/app/services/mailer.py
"""Outgoing email. SMTP when SMTP_HOST is set; otherwise the message is written to the API log.

The log fallback lets a dev machine use "forgot password" without a mail account
(`docker compose logs api` shows the link). Production must set SMTP_*.
"""

from __future__ import annotations

import asyncio
import logging
import smtplib
import ssl
from email.message import EmailMessage
from email.utils import formataddr
from typing import Annotated, Protocol

from fastapi import Depends

from app.core.config import Settings, get_settings

log = logging.getLogger(__name__)


class Mailer(Protocol):
    async def send(self, to: str, subject: str, text: str, html: str) -> None: ...


class SmtpMailer:
    def __init__(self, settings: Settings) -> None:
        self.s = settings

    def _send_sync(self, msg: EmailMessage) -> None:
        s = self.s
        assert s.smtp_host
        context = ssl.create_default_context()
        if s.smtp_security == "ssl":
            server: smtplib.SMTP = smtplib.SMTP_SSL(s.smtp_host, s.smtp_port, timeout=20, context=context)
        else:
            server = smtplib.SMTP(s.smtp_host, s.smtp_port, timeout=20)
        with server:
            if s.smtp_security == "starttls":
                server.starttls(context=context)
            if s.smtp_username:
                server.login(s.smtp_username, s.smtp_password or "")
            server.send_message(msg)

    async def send(self, to: str, subject: str, text: str, html: str) -> None:
        msg = EmailMessage()
        msg["From"] = self.s.smtp_from
        msg["To"] = to
        msg["Subject"] = subject
        msg.set_content(text)
        msg.add_alternative(html, subtype="html")
        await asyncio.to_thread(self._send_sync, msg)


class LogMailer:
    """Dev fallback: no SMTP configured."""

    async def send(self, to: str, subject: str, text: str, html: str) -> None:
        log.warning("SMTP_HOST is not set, email NOT sent. To: %s | Subject: %s\n%s", to, subject, text)


def get_mailer(settings: Annotated[Settings, Depends(get_settings)]) -> Mailer:
    """FastAPI dependency (overridden in tests)."""
    return SmtpMailer(settings) if settings.smtp_host else LogMailer()


def _esc(value: str) -> str:
    return value.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def password_reset_email(name: str, link: str, ttl_min: int) -> tuple[str, str, str]:
    """(subject, plain text, html) of the reset email. English, like the rest of the site."""
    hello = f"Hi {name}," if name else "Hi,"
    subject = "Reset your LYDATA password"
    text = (
        f"{hello}\n\n"
        "We received a request to reset the password of your LYDATA account.\n"
        f"Open this link to choose a new password (valid for {ttl_min} minutes, single use):\n\n"
        f"{link}\n\n"
        "If you did not ask for this, ignore this email: your password stays the same.\n"
    )
    html = f"""<!doctype html>
<html><body style="margin:0;background:#f5f5f4;font-family:Arial,Helvetica,sans-serif;color:#1c1917">
  <table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="padding:32px 12px">
    <tr><td align="center">
      <table role="presentation" width="480" cellpadding="0" cellspacing="0"
             style="max-width:480px;background:#ffffff;border:1px solid #e7e5e4;border-radius:16px;padding:32px">
        <tr><td>
          <h1 style="margin:0 0 16px;font-size:20px">Reset your password</h1>
          <p style="margin:0 0 12px;font-size:14px;line-height:1.6">{_esc(hello)}</p>
          <p style="margin:0 0 20px;font-size:14px;line-height:1.6">
            We received a request to reset the password of your LYDATA account.
            The button below works once and expires in {ttl_min} minutes.
          </p>
          <p style="margin:0 0 24px">
            <a href="{_esc(link)}" style="display:inline-block;background:#974c86;color:#ffffff;text-decoration:none;
               font-weight:bold;font-size:14px;padding:12px 20px;border-radius:8px">Choose a new password</a>
          </p>
          <p style="margin:0 0 8px;font-size:12px;color:#78716c">Or paste this link into your browser:</p>
          <p style="margin:0 0 20px;font-size:12px;word-break:break-all"><a href="{_esc(link)}">{_esc(link)}</a></p>
          <p style="margin:0;font-size:12px;color:#78716c">
            Didn't ask for this? Ignore this email: your password stays the same.
          </p>
        </td></tr>
      </table>
    </td></tr>
  </table>
</body></html>"""
    return subject, text, html
