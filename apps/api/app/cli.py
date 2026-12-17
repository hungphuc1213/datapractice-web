# apps/api/app/cli.py
"""Admin CLI (no self sign-up: architecture §5).

    python -m app.cli create-user --email admin@example.com --name "Admin" --role admin
    python -m app.cli set-password --email student@example.com
    python -m app.cli seed-discuss --admin-email admin@example.com     # starter Discuss posts (idempotent)
    python -m app.cli sync-sanity                                      # lesson / quiz / topic texts from Sanity

Passwords are asked interactively (or read from --password for scripts). Uses DATABASE_URL.
"""

from __future__ import annotations

import argparse
import getpass
import sys

from app.core.config import get_settings, libpq_url
from app.core.security import hash_password

MIN_PASSWORD_LEN = 8


def _read_password(given: str | None) -> str:
    if given:
        password = given
    else:
        password = getpass.getpass("Password: ")
        if password != getpass.getpass("Repeat password: "):
            raise SystemExit("passwords do not match")
    if len(password) < MIN_PASSWORD_LEN:
        raise SystemExit(f"password must have at least {MIN_PASSWORD_LEN} characters")
    return password


def _connect():  # type: ignore[no-untyped-def]
    import psycopg

    return psycopg.connect(libpq_url(get_settings().database_url))


def create_user(email: str, name: str, role: str, password: str) -> None:
    import psycopg

    with _connect() as conn:
        try:
            conn.execute(
                "INSERT INTO users (email, password_hash, full_name, role) VALUES (%s, %s, %s, %s)",
                (email.strip().lower(), hash_password(password), name, role),
            )
        except psycopg.errors.UniqueViolation:
            raise SystemExit(f"user {email} already exists (use set-password)") from None


def set_password(email: str, password: str) -> None:
    """New password; signs the account out of every device (password_changed_at)."""
    with _connect() as conn:
        cur = conn.execute(
            "UPDATE users SET password_hash = %s, password_changed_at = now() WHERE email = %s", (hash_password(password), email.strip().lower())
        )
        if cur.rowcount == 0:
            raise SystemExit(f"no user with email {email}")


# Starter posts for an empty Discuss board (audit 2026-12-03). Written by an admin account; skipped when a post
# with the same title already exists, so the command can be run again safely.
SEED_POSTS: list[tuple[str, str, str]] = [
    (
        "announcement",
        "Chào mừng đến LYDATA · Nội quy mục Thảo luận",
        "Chào bạn! Đây là nơi hỏi đáp, góp ý và chia sẻ kinh nghiệm học Data Analytics.\n\n"
        "Nội quy ngắn:\n"
        "1. Tôn trọng mọi người, góp ý về bài làm chứ không về con người.\n"
        "2. Không đăng lời giải hoàn chỉnh ở các mục chung. Muốn bàn lời giải, hãy dùng mục \"Bài tập\" và gắn đúng bài: "
        "thread đó chỉ hiện với người đã giải xong bài.\n"
        "3. Hỏi bài: ghi rõ bạn đã thử gì, lỗi nhận được là gì (dán thông báo lỗi, không cần dán toàn bộ code).\n"
        "4. Không chia sẻ thông tin cá nhân (số điện thoại, email, tài khoản ngân hàng) trên diễn đàn.\n"
        "5. Phát hiện lỗ hổng bảo mật? Đừng đăng ở đây: gửi email riêng theo địa chỉ ở trang Chính sách bảo vệ dữ liệu.\n\n"
        "Chúc bạn học vui!",
    ),
    (
        "idea",
        "Hỏi đáp lộ trình: nên học khoá nào trước?",
        "Lộ trình gợi ý cho người mới bắt đầu:\n\n"
        "1. Excel for Data Analysis: làm quen dữ liệu dạng bảng, hàm, pivot.\n"
        "2. SQL Fundamentals → Intermediate SQL: truy vấn, JOIN, GROUP BY, CTE, window function.\n"
        "3. Python Fundamentals → Intermediate Python → Python for Data Analysis (pandas).\n"
        "4. Statistics for Data Analysis: mô tả, phân phối, kiểm định.\n"
        "5. Git for Data Analysis: quản lý phiên bản cho project.\n\n"
        "Học song song: Data Foundations, Critical Thinking, Data Visualization, KPI Metrics, Data Storytelling.\n\n"
        "Bạn đang ở bước nào, mục tiêu là gì (chuyển nghề, đi làm DA, làm báo cáo cho team…)? Bình luận bên dưới để được góp ý lộ trình riêng.",
    ),
    (
        "announcement",
        "Thử thách tuần #1: 3 bài SQL Easy",
        "Thử thách tuần này: giải 3 bài Easy bất kỳ trong khoá SQL Fundamentals (miễn phí trọn khóa).\n\n"
        "Cách tham gia:\n"
        "• Nộp bài và đạt Accepted.\n"
        "• Bình luận bên dưới: bài khó nhất với bạn là bài nào, bạn mắc kẹt ở đâu và gỡ ra sao (không dán code lời giải).\n\n"
        "Điểm của các bài này được tính vào Bảng xếp hạng tuần.",
    ),
]


def seed_discuss(admin_email: str) -> int:
    with _connect() as conn:
        row = conn.execute(
            "SELECT id FROM users WHERE email = %s AND role = 'admin'", (admin_email.strip().lower(),)
        ).fetchone()
        if row is None:
            raise SystemExit(f"no admin account with email {admin_email}")
        added = 0
        for category, title, body in SEED_POSTS:
            exists = conn.execute("SELECT 1 FROM discuss_posts WHERE title = %s", (title,)).fetchone()
            if exists:
                continue
            conn.execute(
                "INSERT INTO discuss_posts (user_id, category, title, body) VALUES (%s, %s, %s, %s)",
                (row[0], category, title, body),
            )
            added += 1
        return added


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="python -m app.cli")
    sub = parser.add_subparsers(dest="command", required=True)
    create = sub.add_parser("create-user", help="create a student or admin account")
    create.add_argument("--email", required=True)
    create.add_argument("--name", default="")
    create.add_argument("--role", choices=["student", "admin"], default="student")
    create.add_argument("--password", help="non-interactive (scripts only; visible in shell history)")
    reset = sub.add_parser("set-password", help="reset a user's password")
    reset.add_argument("--email", required=True)
    reset.add_argument("--password")
    seed = sub.add_parser("seed-discuss", help="add the starter Discuss posts (idempotent)")
    seed.add_argument("--admin-email", required=True)
    sub.add_parser("premium-check", help="run the Premium reminder / close job once and print what it did")
    check = sub.add_parser("analytics-check", help="print the admin dashboard data (checks every query)")
    check.add_argument("--period", default="30d")
    sub.add_parser("sync-sanity", help="copy lesson, quiz, topic texts from Sanity into the DB (architecture §12)")
    args = parser.parse_args(argv)

    if args.command == "sync-sanity":
        import json

        from app.services.sanity_content import sync_from_sanity

        settings = get_settings()
        if settings.content_source != "sanity":
            print("CONTENT_SOURCE is not 'sanity': nothing to do")
            return 0
        report = sync_from_sanity(settings)
        print(json.dumps(report.as_dict(), ensure_ascii=False, indent=1))
        return 1 if report.skipped else 0

    if args.command == "premium-check":
        import asyncio
        import json

        from app.db.session import make_engine, make_sessionmaker
        from app.services.mailer import LogMailer, SmtpMailer
        from app.services.premium_lifecycle import run_once

        async def run_job() -> dict:  # type: ignore[type-arg]
            settings = get_settings()
            engine = make_engine(settings.database_url, null_pool=True)
            try:
                mailer = SmtpMailer(settings) if settings.smtp_host else LogMailer()
                async with make_sessionmaker(engine)() as session:
                    return (await run_once(session, mailer, settings.public_base_url)).as_dict()
            finally:
                await engine.dispose()

        print(json.dumps(asyncio.run(run_job())))
        return 0

    if args.command == "analytics-check":
        import asyncio
        import json

        from app.db.session import make_engine, make_sessionmaker
        from app.services.analytics import dashboard

        async def run() -> dict:  # type: ignore[type-arg]
            engine = make_engine(get_settings().database_url, null_pool=True)
            try:
                async with make_sessionmaker(engine)() as session:
                    return await dashboard(session, args.period, "Asia/Ho_Chi_Minh")
            finally:
                await engine.dispose()

        data = asyncio.run(run())
        for key in ("recent", "top"):  # no emails in the deploy log
            for row in data[key]:
                row["email"] = "…"
        for row in data["records"]["learners"]:  # nor contact details
            row["email"], row["phone"], row["goal"] = "…", None, None
        print(json.dumps(data, ensure_ascii=False, indent=1, default=str))
        return 0

    if args.command == "seed-discuss":
        print(f"added {seed_discuss(args.admin_email)} starter post(s)")
        return 0

    password = _read_password(args.password)
    if args.command == "create-user":
        create_user(args.email, args.name, args.role, password)
        print(f"created {args.role} {args.email.lower()}")
    else:
        set_password(args.email, password)
        print(f"password updated for {args.email.lower()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
