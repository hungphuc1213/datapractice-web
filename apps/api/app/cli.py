# apps/api/app/cli.py
"""Admin CLI (no self sign-up: architecture §5).

    python -m app.cli create-user --email admin@example.com --name "Admin" --role admin
    python -m app.cli set-password --email student@example.com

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
    with _connect() as conn:
        cur = conn.execute(
            "UPDATE users SET password_hash = %s WHERE email = %s", (hash_password(password), email.strip().lower())
        )
        if cur.rowcount == 0:
            raise SystemExit(f"no user with email {email}")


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
    args = parser.parse_args(argv)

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
