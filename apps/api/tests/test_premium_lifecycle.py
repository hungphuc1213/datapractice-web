# apps/api/tests/test_premium_lifecycle.py
"""Premium end dates (owner request 2026-12-15): which message is due, links that dedupe, email texts."""

from __future__ import annotations

import datetime as dt
from types import SimpleNamespace

from app.services import access, payments
from app.services.premium_lifecycle import premium_email, renew_link, step_for

UTC = dt.UTC
NOW = dt.datetime(2026, 12, 15, 8, 0, tzinfo=UTC)


def test_three_month_plan_ends_exactly_three_months_later() -> None:
    user = SimpleNamespace(plan="free", premium_until=None, role="student")
    until = payments.extended_until(user, 3, NOW)  # type: ignore[arg-type]
    assert until == dt.datetime(2027, 3, 15, 8, 0, tzinfo=UTC)
    user.plan, user.premium_until = "premium", until
    assert access.has_premium(user, until - dt.timedelta(seconds=1))  # type: ignore[arg-type]
    assert not access.has_premium(user, until)  # type: ignore[arg-type]
    # Renewing before the end adds the months after the current end, not from today.
    assert payments.extended_until(user, 1, NOW) == dt.datetime(2027, 4, 15, 8, 0, tzinfo=UTC)  # type: ignore[arg-type]


def test_step_for() -> None:
    assert step_for(NOW + dt.timedelta(days=20), NOW) is None
    assert step_for(NOW + dt.timedelta(days=7), NOW) == 7
    assert step_for(NOW + dt.timedelta(days=3), NOW) == 7
    assert step_for(NOW + dt.timedelta(hours=23), NOW) == 1
    assert step_for(NOW, NOW) == 0
    assert step_for(NOW - dt.timedelta(days=1), NOW) == 0


def test_renew_link_is_unique_per_end_date_and_step() -> None:
    until = dt.datetime(2027, 3, 14, 20, 0, tzinfo=UTC)  # 15/03 in Vietnam
    assert renew_link(until, 7) == "/pricing?renew=2027-03-15&step=7"
    assert renew_link(until, 7) != renew_link(until, 1) != renew_link(until, 0)


def test_emails_name_the_end_date_and_escape() -> None:
    until = dt.datetime(2027, 3, 14, 20, 0, tzinfo=UTC)
    title, body, subject, text_body, html = premium_email("<b>An</b>", until, 7, "https://x.test/")
    assert "15/03/2027" in subject and "15/03/2027" in body and "sắp hết hạn" in title
    assert "https://x.test/pricing" in text_body and 'href="https://x.test/pricing"' in html
    assert "<b>An</b>" not in html and "&lt;b&gt;An&lt;/b&gt;" in html
    title, body, subject, *_ = premium_email("", until, 0, "https://x.test")
    assert "đã hết hạn" in title and "đã hết hạn" in subject and len(body) <= 160
