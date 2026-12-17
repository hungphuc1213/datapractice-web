# apps/api/app/api/v1/payments.py
"""Premium checkout by bank transfer (decision 2026-12-01).

Learner:  GET  /api/payments/config                      plans + the center's bank accounts (public)
          POST /api/payments/orders                      create an order (code = transfer memo) + VietQR
          GET  /api/payments/orders                      my latest orders
          POST /api/payments/orders/{code}/transferred   "I have transferred"
          (new orders and reported transfers: bell notification + email to the admins, decision 2026-12-03)
          POST /api/payments/orders/{code}/cancel
Admin:    GET  /api/admin/payments?status=open|all
          POST /api/admin/payments/{code}/confirm        money arrived -> Premium extended, learner emailed
          POST /api/admin/payments/{code}/reject
"""

from __future__ import annotations

from typing import Annotated, Literal

from fastapi import APIRouter, BackgroundTasks, Depends

from app.api.deps import AdminUser, CurrentUser, SessionDep, SettingsDep
from app.core.config import Settings
from app.core.errors import ApiError
from app.models import PaymentOrder, User
from app.schemas.payments import (
    AdminOrderOut,
    DecisionIn,
    OrderIn,
    OrderOut,
    PaymentConfig,
    PlanPrice,
)
from app.services import payments, sheets
from app.services.mailer import Mailer, get_mailer

MailerDep = Annotated[Mailer, Depends(get_mailer)]

router = APIRouter(tags=["payments"])


def _out(order: PaymentOrder, settings: Settings) -> dict[str, object]:
    account = payments.bank(settings, order.bank_code)
    state = payments.status_of(order)
    return {
        "code": order.code,
        "audience": order.audience,
        "months": order.months,
        "amount": order.amount,
        "status": state,
        "bank": account,
        # The QR is only useful while the order can still be paid.
        "qr_url": payments.qr_url(account, order.amount, order.code) if account and state in payments.OPEN else None,
        "created_at": order.created_at,
        "expires_at": order.expires_at,
        "transferred_at": order.transferred_at,
        "decided_at": order.decided_at,
        "note": order.note,
    }


def _admin_out(order: PaymentOrder, user: User, settings: Settings) -> AdminOrderOut:
    return AdminOrderOut(
        **_out(order, settings),  # type: ignore[arg-type]
        user_email=user.email,
        user_name=user.full_name,
        student_proof=order.student_proof,
        buyer_name=order.buyer_name,
        buyer_email=order.buyer_email,
        buyer_phone=order.buyer_phone,
        buyer_occupation=order.buyer_occupation,
        buyer_goal=order.buyer_goal,
        premium_until=user.premium_until,
    )


@router.get("/payments/config", response_model=PaymentConfig)
async def config(settings: SettingsDep) -> PaymentConfig:
    accounts = payments.banks(settings)
    return PaymentConfig(
        enabled=bool(accounts),
        plans={aud: [PlanPrice(months=m, price=p) for m, p in sorted(prices.items())] for aud, prices in payments.PLANS.items()},  # type: ignore[misc]
        banks=accounts,
    )


async def _email(
    tasks: BackgroundTasks, session: SessionDep, settings: Settings, mailer: Mailer, event: str, order: PaymentOrder, user: User
) -> None:
    """Email the admins after the response (ADMIN_NOTIFY_EMAILS, else every active admin account)."""
    recipients = await payments.admin_emails(session, settings)
    if recipients:
        admin_url = f"{settings.public_base_url.rstrip('/')}/admin/payments"
        tasks.add_task(payments.email_admins, mailer, recipients, *payments.order_email(order, user.email, event, admin_url))


def _sheet(tasks: BackgroundTasks, settings: Settings, event: str, order: PaymentOrder, user: User) -> None:
    """Mirror the order to the Google Sheet after the response (no-op without GOOGLE_SHEET_WEBHOOK_URL)."""
    if settings.google_sheet_webhook_url:
        tasks.add_task(sheets.push, settings, sheets.payload(event, order, user, settings.google_sheet_secret))


@router.post("/payments/orders", response_model=OrderOut, status_code=201)
async def create_order(
    body: OrderIn, user: CurrentUser, session: SessionDep, settings: SettingsDep, tasks: BackgroundTasks, mailer: MailerDep
) -> OrderOut:
    if not payments.banks(settings):
        raise ApiError(503, "payment_disabled", "Online payment is not available yet")
    buyer = {
        "name": body.full_name,
        "email": body.email,
        "phone": body.phone,
        "occupation": body.occupation,
        "goal": body.goal,
    }
    order = await payments.create_order(
        session, settings, user, body.audience, body.months, body.bank_code, body.student_proof, buyer
    )
    _sheet(tasks, settings, "created", order, user)
    await payments.notify_admins(session, order, "created")
    await _email(tasks, session, settings, mailer, "created", order, user)
    return OrderOut(**_out(order, settings))  # type: ignore[arg-type]


@router.get("/payments/orders", response_model=list[OrderOut])
async def my_orders(user: CurrentUser, session: SessionDep, settings: SettingsDep) -> list[OrderOut]:
    return [OrderOut(**_out(o, settings)) for o in await payments.mine(session, user.id)]  # type: ignore[arg-type]


@router.post("/payments/orders/{code}/transferred", response_model=OrderOut)
async def transferred(
    code: str, user: CurrentUser, session: SessionDep, settings: SettingsDep, tasks: BackgroundTasks, mailer: MailerDep
) -> OrderOut:
    order = await payments.mark_transferred(session, await payments.own_order(session, user.id, code))
    _sheet(tasks, settings, "transferred", order, user)
    await payments.notify_admins(session, order, "transferred")
    await _email(tasks, session, settings, mailer, "transferred", order, user)
    return OrderOut(**_out(order, settings))  # type: ignore[arg-type]


@router.post("/payments/orders/{code}/cancel", response_model=OrderOut)
async def cancel(code: str, user: CurrentUser, session: SessionDep, settings: SettingsDep) -> OrderOut:
    order = await payments.cancel(session, await payments.own_order(session, user.id, code))
    return OrderOut(**_out(order, settings))  # type: ignore[arg-type]


@router.get("/admin/payments", response_model=list[AdminOrderOut])
async def admin_list(
    _admin: AdminUser, session: SessionDep, settings: SettingsDep, status: Literal["open", "all"] = "open"
) -> list[AdminOrderOut]:
    return [_admin_out(o, u, settings) for o, u in await payments.admin_list(session, open_only=status == "open")]


@router.post("/admin/payments/{code}/confirm", response_model=AdminOrderOut)
async def admin_confirm(
    code: str,
    body: DecisionIn,
    admin: AdminUser,
    session: SessionDep,
    settings: SettingsDep,
    tasks: BackgroundTasks,
    mailer: MailerDep,
) -> AdminOrderOut:
    order, user = await payments.admin_order(session, code)
    await payments.confirm(session, order, user, admin, body.note)
    _sheet(tasks, settings, "paid", order, user)
    # Besides the bell notification, the learner gets an email (account email + the order's contact email).
    # Sent after the response; an SMTP failure is only logged.
    tasks.add_task(
        payments.email_admins,
        mailer,
        payments.learner_recipients(order, user),
        *payments.premium_activated_email(order, user, settings.public_base_url),
    )
    return _admin_out(order, user, settings)


@router.post("/admin/payments/{code}/reject", response_model=AdminOrderOut)
async def admin_reject(
    code: str, body: DecisionIn, admin: AdminUser, session: SessionDep, settings: SettingsDep, tasks: BackgroundTasks
) -> AdminOrderOut:
    order, user = await payments.admin_order(session, code)
    await payments.reject(session, order, user, admin, body.note)
    _sheet(tasks, settings, "rejected", order, user)
    return _admin_out(order, user, settings)
