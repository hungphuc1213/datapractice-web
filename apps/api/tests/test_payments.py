# apps/api/tests/test_payments.py
"""Premium checkout by bank transfer (decision 2026-12-01): prices, VietQR, order flow, admin confirmation."""

from __future__ import annotations

import datetime as dt
from collections.abc import Iterator
from types import SimpleNamespace
from typing import Any
from urllib.parse import parse_qs, urlsplit

import psycopg
import pytest

from app.core.config import libpq_url
from app.schemas.payments import BankAccount
from app.services import payments
from app.services.mailer import get_mailer

from .conftest import PASSWORD

BANKS = [
    {"code": "ACB", "name": "ACB", "bin": "970416", "account_no": "123456789", "account_name": "TRUNG TAM LYDATA"},
    {"code": "VCB", "name": "Vietcombank", "bin": "970436", "account_no": "0011223344", "account_name": "TRUNG TAM LYDATA"},
]
UTC = dt.UTC
FORM = {
    "full_name": "Nguyen Van An",
    "email": "an@example.com",
    "phone": "0901234567",
    "occupation": "Data Analyst",
    "goal": "Chuyển ngành sang Data Analyst trong 6 tháng",
}


# ---------------------------------------------------------------- pure helpers


def test_price_table() -> None:
    assert payments.price("individual", 12) == 1_490_000
    with pytest.raises(Exception):
        payments.price("student", 12)  # Student price withdrawn (2026-12-02)
    for audience, plan in payments.PLANS.items():
        assert sorted(plan) == [1, 3, 6, 12], audience
        # Longer plans are cheaper per month.
        per_month = [plan[m] / m for m in sorted(plan)]
        assert per_month == sorted(per_month, reverse=True), audience
    with pytest.raises(Exception):
        payments.price("individual", 2)


def test_code_format() -> None:
    codes = {payments.new_code("LYD") for _ in range(200)}
    assert len(codes) == 200
    for code in codes:
        assert code.startswith("LYD") and len(code) == 9
        assert not set(code[3:]) & set("01OIL")


def test_qr_url_prefills_amount_and_memo() -> None:
    account = BankAccount(**BANKS[0])
    url = payments.qr_url(account, 499_000, "LYDABC234")
    parts = urlsplit(url)
    assert parts.netloc == "img.vietqr.io"
    assert parts.path == "/image/970416-123456789-qr_only.png"
    query = parse_qs(parts.query)
    assert query["amount"] == ["499000"] and query["addInfo"] == ["LYDABC234"]
    assert query["accountName"] == ["TRUNG TAM LYDATA"]


def test_add_months_clamps_the_day() -> None:
    assert payments.add_months(dt.datetime(2026, 1, 31, tzinfo=UTC), 1) == dt.datetime(2026, 2, 28, tzinfo=UTC)
    assert payments.add_months(dt.datetime(2026, 11, 15, tzinfo=UTC), 3) == dt.datetime(2027, 2, 15, tzinfo=UTC)
    assert payments.add_months(dt.datetime(2026, 12, 1, tzinfo=UTC), 12) == dt.datetime(2027, 12, 1, tzinfo=UTC)


def test_extended_until() -> None:
    now = dt.datetime(2026, 12, 1, tzinfo=UTC)
    free = SimpleNamespace(plan="free", premium_until=None)
    assert payments.extended_until(free, 3, now) == dt.datetime(2027, 3, 1, tzinfo=UTC)  # type: ignore[arg-type]
    running = SimpleNamespace(plan="premium", premium_until=dt.datetime(2027, 1, 10, tzinfo=UTC))
    assert payments.extended_until(running, 1, now) == dt.datetime(2027, 2, 10, tzinfo=UTC)  # type: ignore[arg-type]
    lapsed = SimpleNamespace(plan="premium", premium_until=dt.datetime(2026, 6, 1, tzinfo=UTC))
    assert payments.extended_until(lapsed, 1, now) == dt.datetime(2027, 1, 1, tzinfo=UTC)  # type: ignore[arg-type]
    forever = SimpleNamespace(plan="premium", premium_until=None)
    assert payments.extended_until(forever, 12, now) is None  # type: ignore[arg-type]


def test_malformed_bank_entries_are_skipped() -> None:
    settings = SimpleNamespace(payment_banks=[BANKS[0], {"code": "X"}])
    assert [b.code for b in payments.banks(settings)] == ["ACB"]  # type: ignore[arg-type]
    assert payments.bank(settings, "acb") is not None  # type: ignore[arg-type]


# ---------------------------------------------------------------- API


@pytest.fixture
def db(database_url: str, seeded: dict[str, Any]) -> Iterator[Any]:
    with psycopg.connect(libpq_url(database_url), autocommit=True) as conn:

        def reset() -> None:
            conn.execute("DELETE FROM payment_orders")
            conn.execute("DELETE FROM student_email_otps")
            conn.execute("DELETE FROM notifications WHERE kind = 'system'")
            conn.execute("UPDATE users SET plan = 'free', premium_until = NULL WHERE email = 'student@example.com'")

        reset()
        yield conn
        reset()


class RecordingMailer:
    def __init__(self) -> None:
        self.sent: list[dict[str, str]] = []

    async def send(self, to: str, subject: str, text: str, html: str) -> None:
        self.sent.append({"to": to, "subject": subject, "text": text, "html": html})


@pytest.fixture(autouse=True)
def mailer(app: Any, monkeypatch: pytest.MonkeyPatch, settings: Any) -> Iterator[RecordingMailer]:
    """Never send real email from the tests (the repo .env may hold SMTP settings or ADMIN_NOTIFY_EMAILS)."""
    fake = RecordingMailer()
    monkeypatch.setattr(settings, "admin_notify_emails", "")
    app.dependency_overrides[get_mailer] = lambda: fake
    yield fake
    app.dependency_overrides.pop(get_mailer, None)


@pytest.fixture
def banks_on(monkeypatch: pytest.MonkeyPatch, settings: Any) -> None:
    monkeypatch.setattr(settings, "payment_banks", BANKS)


@pytest.fixture
def admin(app: Any) -> Iterator[Any]:
    from fastapi.testclient import TestClient

    with TestClient(app) as c:
        assert c.post("/api/auth/login", json={"email": "admin@example.com", "password": PASSWORD}).status_code == 200
        yield c


def test_config_is_public(anon: Any, banks_on: None) -> None:
    out = anon.get("/api/payments/config").json()
    assert out["enabled"] is True
    assert [b["code"] for b in out["banks"]] == ["ACB", "VCB"]
    assert {"months": 12, "price": 1_490_000} in out["plans"]["individual"]


def test_disabled_without_bank_accounts(client: Any, db: Any, settings: Any, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(settings, "payment_banks", [])
    assert client.get("/api/payments/config").json()["enabled"] is False
    r = client.post("/api/payments/orders", json={"audience": "individual", "months": 1, "bank_code": "ACB", **FORM})
    assert r.status_code == 503 and r.json()["code"] == "payment_disabled"


def test_order_flow_and_admin_confirm(client: Any, admin: Any, db: Any, banks_on: None) -> None:
    r = client.post("/api/payments/orders", json={"audience": "individual", "months": 3, "bank_code": "vcb", **FORM})
    assert r.status_code == 201, r.text
    order = r.json()
    assert order["status"] == "pending" and order["amount"] == 499_000  # price from the server, not the client
    assert order["bank"]["code"] == "VCB" and order["code"] in order["qr_url"]

    # A second order cancels the first unpaid one.
    second = client.post("/api/payments/orders", json={"audience": "individual", "months": 12, "bank_code": "ACB", **FORM}).json()
    mine = {o["code"]: o["status"] for o in client.get("/api/payments/orders").json()}
    assert mine == {order["code"]: "cancelled", second["code"]: "pending"}

    assert client.post(f"/api/payments/orders/{second['code']}/transferred").json()["status"] == "transferred"
    # Learners cannot confirm their own payment.
    assert client.post(f"/api/admin/payments/{second['code']}/confirm", json={}).status_code == 403

    queue = admin.get("/api/admin/payments").json()
    assert [o["code"] for o in queue] == [second["code"]]
    assert queue[0]["user_email"] == "student@example.com"

    done = admin.post(f"/api/admin/payments/{second['code']}/confirm", json={"note": "VCB 01/12"})
    assert done.status_code == 200 and done.json()["status"] == "paid"
    me = client.get("/api/auth/me").json()
    assert me["has_premium"] is True
    until = db.execute("SELECT premium_until FROM users WHERE email = 'student@example.com'").fetchone()[0]
    assert until > dt.datetime.now(UTC) + dt.timedelta(days=360)
    learner_alerts = db.execute(
        "SELECT count(*) FROM notifications n JOIN users u ON u.id = n.user_id "
        "WHERE n.kind = 'system' AND u.email = 'student@example.com'"
    ).fetchone()[0]
    assert learner_alerts == 1  # "Premium activated"
    # Closed orders cannot be decided twice.
    assert admin.post(f"/api/admin/payments/{second['code']}/reject", json={}).status_code == 409


def test_student_plan_is_withdrawn_and_bank_must_be_listed(client: Any, db: Any, banks_on: None) -> None:
    # The Student price is no longer sold (decision 2026-12-02), even with a school email.
    for proof in (None, "sv@hcmus.edu.vn"):
        body = {"audience": "student", "months": 1, "bank_code": "ACB", "student_proof": proof, **FORM}
        r = client.post("/api/payments/orders", json=body)
        assert r.status_code == 422 and r.json()["code"] == "payment_plan_invalid"
    r = client.post("/api/payments/orders", json={"audience": "individual", "months": 1, "bank_code": "XYZ", **FORM})
    assert r.status_code == 422 and r.json()["code"] == "payment_bank_invalid"
    r = client.post("/api/payments/orders", json={"audience": "individual", "months": 2, "bank_code": "ACB", **FORM})
    assert r.status_code == 422


def test_goal_is_optional(client: Any, admin: Any, db: Any, banks_on: None) -> None:
    base = {"audience": "individual", "months": 1, "bank_code": "ACB"}
    no_goal = {k: v for k, v in FORM.items() if k != "goal"}
    for body in ({**base, **no_goal}, {**base, **no_goal, "goal": "   "}):
        r = client.post("/api/payments/orders", json=body)
        assert r.status_code == 201, r.text
    rows = admin.get("/api/admin/payments").json()
    assert rows[0]["buyer_goal"] is None
    assert client.post("/api/payments/orders", json={**base, **FORM, "goal": "x" * 1001}).status_code == 422


def test_admins_are_notified(client: Any, admin: Any, db: Any, banks_on: None) -> None:
    db.execute("DELETE FROM notifications WHERE kind = 'system'")
    code = client.post("/api/payments/orders", json={"audience": "individual", "months": 3, "bank_code": "ACB", **FORM}).json()["code"]
    client.post(f"/api/payments/orders/{code}/transferred")
    rows = db.execute(
        "SELECT u.email, n.title, n.link FROM notifications n JOIN users u ON u.id = n.user_id "
        "WHERE n.kind = 'system' ORDER BY n.id"
    ).fetchall()
    admin_rows = [r for r in rows if r[0] == "admin@example.com"]
    assert [r[1] for r in admin_rows] == [f"Đăng ký Premium mới: {code}", f"Báo đã chuyển khoản: {code}"]
    assert all(r[2] == "/admin/payments" for r in admin_rows)
    assert not [r for r in rows if r[0] == "student@example.com"]  # learners do not get the admin alert
    bell = admin.get("/api/notifications").json()
    assert any(code in n["title"] for n in bell["items"])


def test_admins_are_emailed_on_new_order_and_transfer(
    client: Any, db: Any, banks_on: None, mailer: RecordingMailer, settings: Any, monkeypatch: pytest.MonkeyPatch
) -> None:
    # Default recipients: every active admin account (the seed has one; the disabled user is a student).
    code = client.post("/api/payments/orders", json={"audience": "individual", "months": 3, "bank_code": "ACB", **FORM}).json()["code"]
    assert [m["to"] for m in mailer.sent] == ["admin@example.com"]
    first = mailer.sent[0]
    assert code in first["subject"] and "Đăng ký Premium mới" in first["subject"] and "499.000đ" in first["subject"]
    assert "0901234567" in first["text"] and "student@example.com" in first["text"]
    assert "/admin/payments" in first["text"]
    client.post(f"/api/payments/orders/{code}/transferred")
    assert len(mailer.sent) == 2 and "báo đã chuyển khoản" in mailer.sent[1]["subject"]

    # ADMIN_NOTIFY_EMAILS overrides the admin accounts (comma-separated in .env).
    mailer.sent.clear()
    monkeypatch.setattr(settings, "admin_notify_emails", "owner@example.com, ops@example.com")
    client.post("/api/payments/orders", json={"audience": "individual", "months": 1, "bank_code": "ACB", **FORM})
    assert sorted(m["to"] for m in mailer.sent) == ["ops@example.com", "owner@example.com"]


def test_learner_is_emailed_when_the_payment_is_confirmed(
    client: Any, admin: Any, db: Any, banks_on: None, mailer: RecordingMailer
) -> None:
    code = client.post("/api/payments/orders", json={"audience": "individual", "months": 3, "bank_code": "ACB", **FORM}).json()["code"]
    mailer.sent.clear()  # the admin emails of the new order
    assert admin.post(f"/api/admin/payments/{code}/confirm", json={}).status_code == 200
    # Account email + the contact email of the order form, once each.
    assert sorted(m["to"] for m in mailer.sent) == ["an@example.com", "student@example.com"]
    mail = mailer.sent[0]
    assert code in mail["subject"] and "Premium đã được kích hoạt" in mail["subject"]
    assert "Premium 3 tháng" in mail["text"] and "499.000đ" in mail["text"] and "/courses" not in mail["text"]
    assert "Nguyen Van An" in mail["text"]


def test_premium_email_escapes_and_dedupes() -> None:
    order = SimpleNamespace(code="LYDABC234", months=1, amount=199_000, buyer_name="<b>x</b>", buyer_email=" A@B.C ")
    user = SimpleNamespace(email="a@b.c", full_name="", premium_until=dt.datetime(2027, 1, 3, 20, 0, tzinfo=UTC))
    assert payments.learner_recipients(order, user) == ["a@b.c"]  # type: ignore[arg-type]
    subject, text, html = payments.premium_activated_email(order, user, "https://x.test/")  # type: ignore[arg-type]
    assert "<b>x</b>" not in html and "&lt;b&gt;x&lt;/b&gt;" in html
    assert "04/01/2027" in text  # Vietnam time
    assert 'href="https://x.test/"' in html


def test_order_email_escapes_learner_input() -> None:
    order = SimpleNamespace(
        code="LYDABC234", months=1, amount=199_000, bank_code="ACB", buyer_name="<script>x</script>",
        buyer_email="a@b.c", buyer_phone="1", buyer_occupation=None, buyer_goal="A & B",
        created_at=dt.datetime(2026, 12, 3, 8, 0, tzinfo=UTC),
    )
    subject, text, html = payments.order_email(order, "a@b.c", "created", "https://x.test/admin/payments")  # type: ignore[arg-type]
    assert "<script>" not in html and "&lt;script&gt;" in html and "A &amp; B" in html
    assert "<script>x</script>" in text  # plain text part is not HTML
    assert "03/12/2026 15:00" in text  # Vietnam time


def test_admin_notify_emails_setting_accepts_a_comma_list() -> None:
    from app.core.config import Settings

    assert Settings(admin_notify_emails=" a@x.vn, b@y.vn ,a@x.vn").notify_emails() == ["a@x.vn", "b@y.vn"]
    assert Settings(admin_notify_emails='["a@x.vn"]').notify_emails() == ["a@x.vn"]
    assert Settings(admin_notify_emails="").notify_emails() == []


def test_api_security_headers(anon: Any) -> None:
    r = anon.get("/api/payments/config")
    assert r.headers["x-frame-options"] == "DENY"
    assert "frame-ancestors 'none'" in r.headers["content-security-policy"]
    assert "default-src 'none'" in r.headers["content-security-policy"]
    assert r.headers["x-content-type-options"] == "nosniff"
    # Error responses get them too.
    r = anon.get("/api/payments/orders")
    assert r.status_code == 401 and r.headers["x-frame-options"] == "DENY"


def test_expired_order_and_reject(client: Any, admin: Any, db: Any, banks_on: None) -> None:
    code = client.post("/api/payments/orders", json={"audience": "individual", "months": 1, "bank_code": "ACB", **FORM}).json()["code"]
    db.execute("UPDATE payment_orders SET expires_at = now() - interval '1 minute' WHERE code = %s", (code,))
    order = client.get("/api/payments/orders").json()[0]
    assert order["status"] == "expired" and order["qr_url"] is None
    assert client.post(f"/api/payments/orders/{code}/transferred").status_code == 409

    code2 = client.post("/api/payments/orders", json={"audience": "individual", "months": 1, "bank_code": "ACB", **FORM}).json()["code"]
    client.post(f"/api/payments/orders/{code2}/transferred")
    r = admin.post(f"/api/admin/payments/{code2}/reject", json={"note": "Không thấy giao dịch"})
    assert r.json()["status"] == "rejected"
    assert client.get("/api/auth/me").json()["has_premium"] is False


def test_registration_form_is_required_and_stored(client: Any, admin: Any, db: Any, banks_on: None) -> None:
    base = {"audience": "individual", "months": 1, "bank_code": "ACB"}
    for missing in ("full_name", "email", "phone", "occupation"):  # goal is optional
        body = {**base, **{k: v for k, v in FORM.items() if k != missing}}
        assert client.post("/api/payments/orders", json=body).status_code == 422, missing
    for bad in ({"email": "not-an-email"}, {"phone": "12345"}, {"full_name": "  "}):
        assert client.post("/api/payments/orders", json={**base, **FORM, **bad}).status_code == 422, bad
    code = client.post("/api/payments/orders", json={**base, **FORM, "full_name": "  Nguyen Van An "}).json()["code"]
    row = next(o for o in admin.get("/api/admin/payments").json() if o["code"] == code)
    assert (row["buyer_name"], row["buyer_email"], row["buyer_phone"], row["buyer_occupation"]) == (
        "Nguyen Van An", "an@example.com", "0901234567", "Data Analyst"
    )
    assert row["buyer_goal"] == FORM["goal"]


def test_default_bank_is_the_centers_mb_account(monkeypatch: pytest.MonkeyPatch) -> None:
    from app.core.config import Settings

    # Unset, and the "[]" that docker compose / .env.example pass, both fall back to the MB account.
    for raw in (None, "[]"):
        if raw is None:
            monkeypatch.delenv("PAYMENT_BANKS", raising=False)
        else:
            monkeypatch.setenv("PAYMENT_BANKS", raw)
        account = Settings(_env_file=None).payment_banks[0]  # type: ignore[call-arg]
        assert (account["bin"], account["account_no"], account["account_name"]) == ("970422", "0769361960", "HUA THI THAO LY")
    monkeypatch.setenv("PAYMENT_BANKS", '[{"code":"ACB","name":"ACB","bin":"970416","account_no":"1","account_name":"X"}]')
    assert Settings(_env_file=None).payment_banks[0]["code"] == "ACB"  # type: ignore[call-arg]


def test_guests_and_other_learners(anon: Any, client: Any, db: Any, banks_on: None) -> None:
    assert anon.post("/api/payments/orders", json={"audience": "individual", "months": 1, "bank_code": "ACB", **FORM}).status_code == 401
    assert anon.get("/api/admin/payments").status_code == 401
    assert client.post("/api/payments/orders/LYDNOPE22/transferred").status_code == 404
