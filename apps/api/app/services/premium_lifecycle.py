"""Premium end dates (owner request 2026-12-15): remind before the end, close the plan when it ends.

Access itself never waits for this job: services/access.has_premium() compares premium_until with the clock on
every request, so a 3-month plan stops opening Premium content at the exact end time. This job adds what the
learner sees around that moment:

  * 7 days and 1 day before the end: bell notification + email "Premium hết hạn ngày dd/mm/yyyy".
  * At the end: bell notification + email "Premium đã hết hạn", and users.plan goes back to 'free'
    (premium_until is kept as history; buying again starts from the purchase date, payments.extended_until).

Each message is sent once per learner and end date: the notification link carries the end date and the step
(/pricing?renew=YYYY-MM-DD&step=7|1|0), and a message whose link already exists is skipped. Renewing moves the
end date, so the reminders of the new date are sent again later. Runs from the API process (main.py lifespan)
every PREMIUM_JOB_MINUTES; a Postgres advisory lock keeps several API workers from running it twice.
"""

from __future__ import annotations

import datetime as dt
import html as _html
import logging
from dataclasses import dataclass

from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from app.services import notifications
from app.services.mailer import Mailer

log = logging.getLogger(__name__)

VN = dt.timezone(dt.timedelta(hours=7))
LOCK_KEY = 74_210_015  # any constant shared by every API worker
STEPS = (7, 1)  # reminder steps, in days before the end
SILENT_AFTER = dt.timedelta(days=3)  # a plan that ended longer ago is closed without a message

DUE_SQL = text(
    """
    SELECT u.id, u.email, u.full_name, u.premium_until
    FROM users u
    WHERE u.role = 'student' AND u.is_active AND u.plan = 'premium' AND u.premium_until IS NOT NULL
      AND u.premium_until <= CAST(:horizon AS timestamptz)
    ORDER BY u.premium_until
    """
)
SENT_SQL = text("SELECT 1 FROM notifications WHERE user_id = :user_id AND link = :link LIMIT 1")
CLOSE_SQL = text("UPDATE users SET plan = 'free' WHERE id = :user_id AND plan = 'premium' AND premium_until <= now()")


@dataclass
class Report:
    reminded: int = 0
    expired: int = 0

    def as_dict(self) -> dict[str, int]:
        return {"reminded": self.reminded, "expired": self.expired}


def step_for(until: dt.datetime, now: dt.datetime) -> int | None:
    """0 = ended, 1 / 7 = reminder step due now, None = nothing due yet."""
    if until <= now:
        return 0
    left = until - now
    for days in sorted(STEPS):
        if left <= dt.timedelta(days=days):
            return days
    return None


def renew_link(until: dt.datetime, step: int) -> str:
    return f"/pricing?renew={until.astimezone(VN).date().isoformat()}&step={step}"


def _e(v: str) -> str:
    return _html.escape(v, quote=True)


def premium_email(name: str, until: dt.datetime, step: int, base_url: str) -> tuple[str, str, str, str, str]:
    """(bell title, bell body, email subject, plain text, html) for a step (7 / 1 days left, or 0 = ended)."""
    date = until.astimezone(VN).strftime("%d/%m/%Y")
    hello = f"Chào {name}," if name else "Chào bạn,"
    link = f"{base_url.rstrip('/')}/pricing"
    if step == 0:
        title = "Premium đã hết hạn / Premium ended"
        body = f"Premium của bạn đã hết hạn ngày {date}. Gia hạn để học tiếp các chủ đề Premium."
        subject = f"[LYDATA] Premium của bạn đã hết hạn ngày {date}"
        lead = (
            f"Gói Premium của bạn đã hết hạn ngày {date}. Tài khoản đã trở về gói Miễn phí: tiến độ, bài đã giải "
            "và chứng chỉ vẫn được giữ nguyên, nhưng các chủ đề Premium đã bị khóa lại."
        )
        cta = "Gia hạn Premium"
        en = f"Your Premium ended on {date}. Your progress is kept; renew to unlock Premium topics again."
    else:
        when = "ngày mai" if step == 1 else f"trong {step} ngày tới"
        title = f"Premium sắp hết hạn ({date})"
        body = f"Premium của bạn hết hạn {when}, ngày {date}. Gia hạn trước để không bị gián đoạn."
        subject = f"[LYDATA] Premium của bạn hết hạn ngày {date}"
        lead = (
            f"Gói Premium của bạn sẽ hết hạn {when}, ngày {date}. Sau ngày này các chủ đề Premium sẽ bị khóa; "
            "gia hạn trước hạn thì thời gian mới được cộng nối tiếp, không mất ngày nào."
        )
        cta = "Gia hạn ngay"
        en = f"Your Premium ends on {date}. Renew before then and the new months are added after that date."
    text_body = f"{hello}\n\n{lead}\n\n{cta}: {link}\n\n{en}\n\nLYDATA\n"
    html = f"""<!doctype html>
<html><body style="margin:0;background:#f5f5f4;font-family:Arial,Helvetica,sans-serif;color:#1c1917">
  <table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="padding:32px 12px">
    <tr><td align="center">
      <table role="presentation" width="520" cellpadding="0" cellspacing="0"
             style="max-width:520px;background:#ffffff;border:1px solid #e7e5e4;border-radius:16px;padding:28px">
        <tr><td>
          <h1 style="margin:0 0 12px;font-size:20px">{_e(title.split(" / ")[0])}</h1>
          <p style="margin:0 0 12px;font-size:14px;line-height:1.6">{_e(hello)}</p>
          <p style="margin:0 0 16px;font-size:14px;line-height:1.6">{_e(lead)}</p>
          <p style="margin:24px 0">
            <a href="{_e(link)}" style="display:inline-block;background:#974c86;color:#ffffff;text-decoration:none;
               font-weight:bold;font-size:14px;padding:12px 20px;border-radius:8px">{_e(cta)}</a>
          </p>
          <p style="margin:0;font-size:12px;color:#78716c">{_e(en)}</p>
        </td></tr>
      </table>
    </td></tr>
  </table>
</body></html>"""
    return title, body, subject, text_body, html


async def run_once(
    session: AsyncSession, mailer: Mailer, base_url: str, now: dt.datetime | None = None
) -> Report:
    """Send the due reminders and close ended plans. Safe to call often (idempotent)."""
    now = now or dt.datetime.now(dt.UTC)
    report = Report()
    got = (await session.execute(text("SELECT pg_try_advisory_xact_lock(:k)"), {"k": LOCK_KEY})).scalar_one()
    if not got:
        return report  # another API worker is on it
    rows = (await session.execute(DUE_SQL, {"horizon": now + dt.timedelta(days=max(STEPS))})).all()
    mails: list[tuple[str, str, str, str]] = []
    for r in rows:
        step = step_for(r.premium_until, now)
        if step is None:
            continue
        link = renew_link(r.premium_until, step)
        already = (await session.execute(SENT_SQL, {"user_id": r.id, "link": link})).first() is not None
        if step == 0:
            await session.execute(CLOSE_SQL, {"user_id": r.id})
            report.expired += 1
        if already or (step == 0 and now - r.premium_until > SILENT_AFTER):
            continue  # sent before, or ended long before this job first saw it: close quietly
        title, body, subject, text_body, html = premium_email((r.full_name or "").strip(), r.premium_until, step, base_url)
        await notifications.notify(session, r.id, "system", title, body, link)
        mails.append((r.email, subject, text_body, html))
        if step:
            report.reminded += 1
    await session.commit()
    for to, subject, text_body, html in mails:  # after the commit: a slow SMTP server never holds the lock
        try:
            await mailer.send(to, subject, text_body, html)
        except Exception:  # noqa: BLE001 - the bell notification already exists
            log.exception("Premium reminder email to %s failed", to)
    return report
