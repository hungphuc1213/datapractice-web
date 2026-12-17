# apps/api/app/services/payments.py
"""Premium checkout by bank transfer (decision 2026-12-01).

Flow: the learner picks a plan and one of the center's bank accounts -> an order with a unique code is
created (the code is the transfer memo) -> the learner scans the VietQR image (bank, account, amount and
memo prefilled) and clicks "I have transferred" -> an admin checks the bank statement and confirms ->
Premium is extended by the plan's months. Prices live here only (the web reads them from /payments/config).
"""

from __future__ import annotations

import calendar
import datetime as dt
import logging
import secrets
import uuid
from urllib.parse import quote, urlencode

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.config import Settings
from app.core.errors import ApiError
from app.models import PaymentOrder, User
from app.schemas.payments import BankAccount
from app.services import notifications
from app.services.mailer import Mailer, _esc

log = logging.getLogger(__name__)

# VND (price table chosen by the center on 2026-12-02). Only the Individual plan is sold: the Student price
# was withdrawn the same day, so audience="student" is refused (payment_plan_invalid).
PLANS: dict[str, dict[int, int]] = {
    "individual": {1: 199_000, 3: 499_000, 6: 899_000, 12: 1_490_000},
}
OPEN = ("pending", "transferred")
# No 0/O/1/I/L: the code is typed by hand into banking apps when the QR is not used.
CODE_ALPHABET = "23456789ABCDEFGHJKMNPQRSTUVWXYZ"


def price(audience: str, months: int) -> int:
    try:
        return PLANS[audience][months]
    except KeyError as exc:
        raise ApiError(422, "payment_plan_invalid", "Unknown plan") from exc


def banks(settings: Settings) -> list[BankAccount]:
    out: list[BankAccount] = []
    for raw in settings.payment_banks:
        try:
            out.append(BankAccount(**raw))
        except Exception:  # noqa: BLE001 - a malformed entry is skipped, not fatal
            continue
    return out


def bank(settings: Settings, code: str) -> BankAccount | None:
    return next((b for b in banks(settings) if b.code.lower() == code.lower()), None)


def new_code(prefix: str) -> str:
    return prefix + "".join(secrets.choice(CODE_ALPHABET) for _ in range(6))


def qr_url(account: BankAccount, amount: int, memo: str) -> str:
    """VietQR code only (img.vietqr.io, template qr_only): any Vietnamese banking app scans it with the
    amount and the memo already filled in."""
    query = urlencode({"amount": amount, "addInfo": memo, "accountName": account.account_name})
    return f"https://img.vietqr.io/image/{quote(account.bin)}-{quote(account.account_no)}-qr_only.png?{query}"


def add_months(when: dt.datetime, months: int) -> dt.datetime:
    month = when.month - 1 + months
    year = when.year + month // 12
    month = month % 12 + 1
    day = min(when.day, calendar.monthrange(year, month)[1])
    return when.replace(year=year, month=month, day=day)


def status_of(order: PaymentOrder, now: dt.datetime | None = None) -> str:
    """'expired' is computed: a pending order past expires_at (a 'transferred' one waits for the admin)."""
    now = now or dt.datetime.now(dt.UTC)
    if order.status == "pending" and order.expires_at <= now:
        return "expired"
    return order.status


def extended_until(user: User, months: int, now: dt.datetime | None = None) -> dt.datetime | None:
    """New Premium end after buying `months`: added after the current end if still running.

    None means a Premium plan without end date (granted by hand): it stays without end date.
    """
    now = now or dt.datetime.now(dt.UTC)
    if user.plan == "premium" and user.premium_until is None:
        return None
    start = user.premium_until if user.plan == "premium" and user.premium_until and user.premium_until > now else now
    return add_months(start, months)


async def create_order(
    session: AsyncSession,
    settings: Settings,
    user: User,
    audience: str,
    months: int,
    bank_code: str,
    student_proof: str | None,
    buyer: dict[str, str],
) -> PaymentOrder:
    amount = price(audience, months)
    if bank(settings, bank_code) is None:
        raise ApiError(422, "payment_bank_invalid", "Choose one of the listed bank accounts")
    proof = None  # Student price withdrawn (2026-12-02): price() above already refused audience="student"
    # One payable order at a time: an older unpaid one is cancelled (a 'transferred' one is kept for the admin).
    for old in (
        await session.scalars(select(PaymentOrder).where(PaymentOrder.user_id == user.id, PaymentOrder.status == "pending"))
    ).all():
        old.status = "cancelled"
    now = dt.datetime.now(dt.UTC)
    code = new_code(settings.payment_code_prefix)
    while await session.scalar(select(PaymentOrder.id).where(PaymentOrder.code == code)) is not None:
        code = new_code(settings.payment_code_prefix)
    order = PaymentOrder(
        code=code,
        user_id=user.id,
        audience=audience,
        months=months,
        amount=amount,
        bank_code=bank_code.upper(),
        student_proof=proof,
        buyer_name=buyer["name"],
        buyer_email=buyer["email"],
        buyer_phone=buyer["phone"],
        buyer_occupation=buyer["occupation"],
        buyer_goal=buyer["goal"],
        status="pending",
        expires_at=now + dt.timedelta(hours=settings.payment_order_ttl_hours),
    )
    session.add(order)
    await session.commit()
    await session.refresh(order)
    return order


async def mine(session: AsyncSession, user_id: uuid.UUID, limit: int = 10) -> list[PaymentOrder]:
    stmt = (
        select(PaymentOrder)
        .where(PaymentOrder.user_id == user_id)
        .order_by(PaymentOrder.created_at.desc(), PaymentOrder.id.desc())
        .limit(limit)
    )
    return list((await session.scalars(stmt)).all())


async def own_order(session: AsyncSession, user_id: uuid.UUID, code: str) -> PaymentOrder:
    order = await session.scalar(select(PaymentOrder).where(PaymentOrder.code == code.upper(), PaymentOrder.user_id == user_id))
    if order is None:
        raise ApiError(404, "not_found", "Order not found")
    return order


async def mark_transferred(session: AsyncSession, order: PaymentOrder) -> PaymentOrder:
    state = status_of(order)
    if state == "transferred":
        return order
    if state != "pending":
        raise ApiError(409, "payment_not_open", "This order can no longer be paid")
    order.status = "transferred"
    order.transferred_at = dt.datetime.now(dt.UTC)
    await session.commit()
    return order


async def cancel(session: AsyncSession, order: PaymentOrder) -> PaymentOrder:
    if order.status != "pending":
        raise ApiError(409, "payment_not_open", "Only an unpaid order can be cancelled")
    order.status = "cancelled"
    await session.commit()
    return order


async def admin_list(session: AsyncSession, open_only: bool, limit: int = 200) -> list[tuple[PaymentOrder, User]]:
    stmt = select(PaymentOrder, User).join(User, User.id == PaymentOrder.user_id)
    if open_only:
        stmt = stmt.where(PaymentOrder.status.in_(OPEN))
    stmt = stmt.order_by(PaymentOrder.created_at.desc(), PaymentOrder.id.desc()).limit(limit)
    return [(o, u) for o, u in (await session.execute(stmt)).all()]


async def admin_order(session: AsyncSession, code: str) -> tuple[PaymentOrder, User]:
    row = (
        await session.execute(
            select(PaymentOrder, User).join(User, User.id == PaymentOrder.user_id).where(PaymentOrder.code == code.upper())
        )
    ).first()
    if row is None:
        raise ApiError(404, "not_found", "Order not found")
    return row[0], row[1]


async def confirm(session: AsyncSession, order: PaymentOrder, user: User, admin: User, note: str | None) -> PaymentOrder:
    """The money arrived: Premium is extended and the learner is notified. Pending or transferred orders only
    (an admin may confirm an expired one when the transfer did arrive late)."""
    if order.status not in OPEN:
        raise ApiError(409, "payment_not_open", "This order is already closed")
    now = dt.datetime.now(dt.UTC)
    user.premium_until = extended_until(user, order.months, now)
    user.plan = "premium"
    order.status = "paid"
    order.decided_at = now
    order.decided_by = admin.id
    order.note = note
    until = user.premium_until.astimezone(dt.timezone(dt.timedelta(hours=7))).strftime("%d/%m/%Y") if user.premium_until else "∞"
    await notifications.notify(
        session,
        user.id,
        "system",
        "Premium đã được kích hoạt / Premium activated",
        f"Đơn {order.code}: Premium có hiệu lực đến {until}. / Order {order.code}: Premium is active until {until}.",
        "/",
    )
    await session.commit()
    return order


async def reject(session: AsyncSession, order: PaymentOrder, user: User, admin: User, note: str | None) -> PaymentOrder:
    if order.status not in OPEN:
        raise ApiError(409, "payment_not_open", "This order is already closed")
    order.status = "rejected"
    order.decided_at = dt.datetime.now(dt.UTC)
    order.decided_by = admin.id
    order.note = note
    reason = f" ({note})" if note else ""
    await notifications.notify(
        session,
        user.id,
        "system",
        "Đơn thanh toán chưa được xác nhận / Payment not confirmed",
        f"Đơn {order.code} chưa được xác nhận{reason}. Liên hệ trung tâm nếu bạn đã chuyển khoản. / "
        f"Order {order.code} was not confirmed{reason}. Contact the center if you did transfer.",
        "/pricing",
    )
    await session.commit()
    return order


async def notify_admins(session: AsyncSession, order: PaymentOrder, event: str) -> None:
    """Bell notification for every admin when a learner registers or reports a transfer (decision 2026-12-02).
    The learner's name is shown as plain text by the web (never as HTML)."""
    admins = (await session.scalars(select(User.id).where(User.role == "admin", User.is_active.is_(True)))).all()
    if not admins:
        return
    who = order.buyer_name or "Học viên"
    price_txt = f"{order.amount:,}".replace(",", ".") + "đ"
    if event == "transferred":
        title = f"Báo đã chuyển khoản: {order.code}"
        body = f"{who} báo đã chuyển {price_txt} (gói {order.months} tháng). Kiểm tra sao kê rồi xác nhận."
    else:
        title = f"Đăng ký Premium mới: {order.code}"
        body = f"{who} đăng ký gói {order.months} tháng, {price_txt}. SĐT {order.buyer_phone or '-'}."
    for admin_id in admins:
        await notifications.notify(session, admin_id, "system", title, body, "/admin/payments")
    await session.commit()


async def admin_emails(session: AsyncSession, settings: Settings) -> list[str]:
    """Who gets the order emails: ADMIN_NOTIFY_EMAILS, else the email of every active admin account."""
    if configured := settings.notify_emails():
        return configured
    rows = await session.scalars(select(User.email).where(User.role == "admin", User.is_active.is_(True)))
    return list(dict.fromkeys(rows.all()))


def order_email(order: PaymentOrder, account_email: str, event: str, admin_url: str) -> tuple[str, str, str]:
    """(subject, plain text, html) of the admin email for a new order ("created") or a reported transfer.
    Vietnamese: it goes to the center's staff. Learner-typed fields are escaped in the HTML part."""
    price_txt = f"{order.amount:,}".replace(",", ".") + "đ"
    created = order.created_at.astimezone(dt.timezone(dt.timedelta(hours=7))).strftime("%d/%m/%Y %H:%M") if order.created_at else ""
    if event == "transferred":
        subject = f"[LYDATA] Học viên báo đã chuyển khoản - đơn {order.code} ({price_txt})"
        lead = "Học viên vừa bấm \"Tôi đã chuyển khoản\". Kiểm tra sao kê rồi xác nhận để kích hoạt Premium."
    else:
        subject = f"[LYDATA] Đăng ký Premium mới - đơn {order.code} ({price_txt})"
        lead = "Có học viên vừa đăng ký gói Premium. Đơn chờ học viên chuyển khoản."
    rows = [
        ("Mã đơn (nội dung CK)", order.code),
        ("Gói", f"Premium {order.months} tháng"),
        ("Số tiền", price_txt),
        ("Ngân hàng nhận", order.bank_code),
        ("Họ tên", order.buyer_name or "-"),
        ("Email liên hệ", order.buyer_email or "-"),
        ("Số điện thoại", order.buyer_phone or "-"),
        ("Nghề nghiệp", order.buyer_occupation or "-"),
        ("Mục tiêu", order.buyer_goal or "-"),
        ("Tài khoản", account_email),
        ("Thời điểm tạo đơn", created),
    ]
    text = f"{lead}\n\n" + "\n".join(f"{k}: {v}" for k, v in rows) + f"\n\nXác nhận đơn: {admin_url}\n"
    cells = "".join(
        f'<tr><td style="padding:6px 12px 6px 0;color:#78716c;white-space:nowrap">{_esc(k)}</td>'
        f'<td style="padding:6px 0;font-weight:bold">{_esc(str(v))}</td></tr>'
        for k, v in rows
    )
    html = f"""<!doctype html>
<html><body style="margin:0;background:#f5f5f4;font-family:Arial,Helvetica,sans-serif;color:#1c1917">
  <table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="padding:32px 12px">
    <tr><td align="center">
      <table role="presentation" width="520" cellpadding="0" cellspacing="0"
             style="max-width:520px;background:#ffffff;border:1px solid #e7e5e4;border-radius:16px;padding:28px">
        <tr><td>
          <h1 style="margin:0 0 8px;font-size:19px">{_esc(subject.replace("[LYDATA] ", ""))}</h1>
          <p style="margin:0 0 16px;font-size:14px;line-height:1.6">{_esc(lead)}</p>
          <table role="presentation" cellpadding="0" cellspacing="0" style="font-size:14px">{cells}</table>
          <p style="margin:24px 0 0">
            <a href="{_esc(admin_url)}" style="display:inline-block;background:#974c86;color:#ffffff;text-decoration:none;
               font-weight:bold;font-size:14px;padding:12px 20px;border-radius:8px">Mở trang duyệt đơn</a>
          </p>
        </td></tr>
      </table>
    </td></tr>
  </table>
</body></html>"""
    return subject, text, html


def learner_recipients(order: PaymentOrder, user: User) -> list[str]:
    """The account email, plus the contact email typed in the order form when it is a different address."""
    out: list[str] = []
    for addr in (user.email, order.buyer_email):
        addr = (addr or "").strip()
        if "@" in addr and addr.lower() not in (a.lower() for a in out):
            out.append(addr)
    return out


def premium_activated_email(order: PaymentOrder, user: User, base_url: str) -> tuple[str, str, str]:
    """(subject, plain text, html) sent to the learner when an admin confirms the payment.
    Vietnamese first (the center's learners), with an English line. Learner-typed fields are escaped in the HTML."""
    vn = dt.timezone(dt.timedelta(hours=7))
    until = user.premium_until.astimezone(vn).strftime("%d/%m/%Y") if user.premium_until else "không giới hạn"
    price_txt = f"{order.amount:,}".replace(",", ".") + "đ"
    name = (order.buyer_name or user.full_name or "").strip()
    hello = f"Chào {name}," if name else "Chào bạn,"
    link = f"{base_url.rstrip('/')}/"
    subject = f"[LYDATA] Premium đã được kích hoạt - đơn {order.code}"
    rows = [
        ("Mã đơn", order.code),
        ("Gói", f"Premium {order.months} tháng"),
        ("Số tiền", price_txt),
        ("Premium có hiệu lực đến", until),
    ]
    text = (
        f"{hello}\n\n"
        "LYDATA đã nhận được thanh toán của bạn và kích hoạt Premium cho tài khoản này.\n\n"
        + "\n".join(f"{k}: {v}" for k, v in rows)
        + f"\n\nBắt đầu học ngay: {link}\n\n"
        f"Your payment for order {order.code} was confirmed: Premium is active until {until}.\n\n"
        "Cảm ơn bạn đã đồng hành cùng LYDATA!\n"
    )
    cells = "".join(
        f'<tr><td style="padding:6px 12px 6px 0;color:#78716c;white-space:nowrap">{_esc(k)}</td>'
        f'<td style="padding:6px 0;font-weight:bold">{_esc(str(v))}</td></tr>'
        for k, v in rows
    )
    html = f"""<!doctype html>
<html><body style="margin:0;background:#f5f5f4;font-family:Arial,Helvetica,sans-serif;color:#1c1917">
  <table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="padding:32px 12px">
    <tr><td align="center">
      <table role="presentation" width="520" cellpadding="0" cellspacing="0"
             style="max-width:520px;background:#ffffff;border:1px solid #e7e5e4;border-radius:16px;padding:28px">
        <tr><td>
          <h1 style="margin:0 0 12px;font-size:20px">Premium đã được kích hoạt 🎉</h1>
          <p style="margin:0 0 12px;font-size:14px;line-height:1.6">{_esc(hello)}</p>
          <p style="margin:0 0 16px;font-size:14px;line-height:1.6">
            LYDATA đã nhận được thanh toán của bạn và kích hoạt Premium cho tài khoản này.
            Toàn bộ khóa học, lý thuyết, quiz và bài tập đã được mở.
          </p>
          <table role="presentation" cellpadding="0" cellspacing="0" style="font-size:14px">{cells}</table>
          <p style="margin:24px 0">
            <a href="{_esc(link)}" style="display:inline-block;background:#974c86;color:#ffffff;text-decoration:none;
               font-weight:bold;font-size:14px;padding:12px 20px;border-radius:8px">Bắt đầu học ngay</a>
          </p>
          <p style="margin:0 0 8px;font-size:12px;color:#78716c">
            Your payment for order {_esc(order.code)} was confirmed: Premium is active until {_esc(until)}.
          </p>
          <p style="margin:0;font-size:12px;color:#78716c">Cảm ơn bạn đã đồng hành cùng LYDATA!</p>
        </td></tr>
      </table>
    </td></tr>
  </table>
</body></html>"""
    return subject, text, html


async def email_admins(mailer: Mailer, recipients: list[str], subject: str, text: str, html: str) -> None:
    """Background task: one email per recipient; a failure is logged and never reaches the learner."""
    for to in recipients:
        try:
            await mailer.send(to, subject, text, html)
        except Exception:  # noqa: BLE001 - SMTP down / bad credentials: the bell notification still exists
            log.exception("Premium email to %s failed", to)
