# apps/api/app/core/config.py
"""Settings from environment variables / .env (architecture §10)."""

from __future__ import annotations

from functools import lru_cache
from pathlib import Path
from typing import Literal

from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

# Repo root .env (apps/api/app/core/config.py -> parents[4]), then a local apps/api/.env.
_REPO_ENV = Path(__file__).resolve().parents[4] / ".env"


# The center's account used when PAYMENT_BANKS is not set (decision 2026-12-02).
DEFAULT_PAYMENT_BANKS: tuple[dict[str, str], ...] = (
    {"code": "MB", "name": "MB Bank", "bin": "970422", "account_no": "0769361960", "account_name": "HUA THI THAO LY"},
)


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=(_REPO_ENV, ".env"), env_file_encoding="utf-8", extra="ignore")

    database_url: str = "postgresql+asyncpg://practice:practice@localhost:5432/practice"

    jwt_secret: str = Field(default="change-me-to-a-long-random-string", min_length=16)
    jwt_ttl_min: int = 720
    cookie_name: str = "practice_session"
    cookie_secure: bool = False  # True in production (HTTPS)
    db_null_pool: bool = False  # tests only: no connection pool (TestClients run on different event loops)
    cors_origins: list[str] = ["http://localhost:3000"]

    # Public bucket, read-only (visible data). The API never gets grading-bucket credentials.
    s3_endpoint: str | None = "http://localhost:9000"
    s3_region: str = "auto"
    s3_public_bucket: str = "practice-public"
    s3_public_key_id: str | None = None
    s3_public_key_secret: str | None = None

    # Local dev / tests: read visible data from a directory laid out like the public bucket
    # (e.g. build/practice-public from scripts/sync_problems.py) instead of S3/MinIO.
    public_data_dir: str | None = None

    visible_rows_limit: int = 200

    # Submissions (architecture §4.2-4.3, §8): queue + anti-abuse limits
    redis_url: str = "redis://localhost:6379/0"
    submit_per_min: int = 5
    run_per_min: int = 20
    max_code_chars: int = 65_536
    poll_after_ms: int = 1000

    # Plans: topics anyone signed in can solve. Every other topic needs Premium (or an admin account).
    free_topics: list[str] = [
        # SQL Fundamentals: whole course (split from SQL for Data Analysis 2026-12-17; Intermediate SQL is Premium)
        "sql-database-basics", "intro-to-sql", "aggregate-and-built-in-functions", "sql-date-time-functions",
        "sql-strings-nulls-casting", "joins-and-unions", "sql-sales-case-study",
        # Excel for Data Analysis: whole course
        "excel-essentials", "excel-conditional-logic", "excel-conditional-aggregation", "excel-lookup-and-reference",
        "excel-text-functions-data-cleaning", "excel-date-time-analysis", "excel-dynamic-arrays", "excel-kpi-reporting-case-studies",
        # Python for Data Analysis: topics 1-4 (GroupBy is topic 3, cleaning topic 4 since 2026-12-02)
        "pandas-fundamentals", "vectorized-ops-apply-map", "groupby-split-apply-combine", "cleaning-and-preparing-data",
        # Statistics: first half (5 of 9)
        "stats-central-tendency", "stats-dispersion-outliers", "stats-distributions", "stats-probability", "stats-random-variables",
        # Data Visualization: the chart + design half (4 of 7); the slide-coaching half is Premium
        "viz-principles", "viz-chart-selection", "viz-shape-color", "viz-text-axes-annotation",
        # KPI Metrics: first half (4 of 8)
        "kpi-metric-kpi-okr", "kpi-metric-frameworks", "kpi-goals-to-metrics", "kpi-business-models",
        # Python Fundamentals: whole course (decision 2026-12-17; was topics 1-5)
        "pyb-basics", "pyb-strings", "pyb-conditions", "pyb-loops", "pyb-lists", "pyb-dicts", "pyb-functions", "pyb-case-orders",
        # Git for Data Analysis: whole course (decision 2026-12-01)
        "git-basics", "git-undo-changes", "git-branching", "git-merging-conflicts", "git-remote", "git-history-tools",
        # Power BI Fundamentals: whole course (decision 2026-12-16)
        "pbi-getting-started", "pbi-power-query", "pbi-data-modeling", "pbi-dax-basics", "pbi-visualization", "pbi-case-study",
        # AI for Data Analyst: whole course (owner decision 2026-12-25)
        "ai-llm-foundations", "ai-prompt-engineering", "ai-assisted-sql", "ai-data-cleaning",
        "ai-eda-insight", "ai-validation", "ai-privacy-governance", "ai-workflow",
        # Critical Thinking & Problem Solving: whole course
        "ct-critical-thinking", "ct-arguments-bias", "ct-define-problem", "ct-root-cause",
        "ct-mece-hypothesis", "ct-issue-tree", "ct-prioritization", "ct-guesstimate",
        # Data Foundations is free as a whole course (services/catalog.py FREE_COURSES).
        # Intermediate Python and Data Storytelling are Premium only.
    ]

    # Sign in with Google / GitHub. A provider is enabled when both its id and secret are set.
    # Register the callback URL {public_base_url}/api/auth/oauth/<provider>/callback with the provider.
    public_base_url: str = "http://localhost:3100"
    google_client_id: str | None = None
    google_client_secret: str | None = None
    github_client_id: str | None = None
    github_client_secret: str | None = None

    # "Query to insight": AI feedback on the learner's written insight (Anthropic Messages API).
    # Without a key the insight is still saved and the learner gets the self-check rubric.
    anthropic_api_key: str | None = None
    anthropic_base_url: str = "https://api.anthropic.com"
    insight_model: str = "claude-haiku-5-5"
    insight_daily_limit: int = 30  # AI gradings per learner per 24h
    insight_cooldown_s: int = 20  # minimum gap between two gradings of the same problem
    # AI tutor on every problem (decision 2026-12-01): hints only; questions per Vietnam calendar day.
    # Provider (decision 2026-12-01, revised): Google Gemini free tier by default (GEMINI_API_KEY from
    # Google AI Studio); "anthropic" uses ANTHROPIC_API_KEY. Free-tier limits are per Google project.
    tutor_provider: Literal["gemini", "anthropic"] = "gemini"
    tutor_model: str = "gemini-3.5-flash-lite"  # with anthropic: e.g. claude-haiku-5-5
    gemini_api_key: str | None = None
    gemini_base_url: str = "https://generativelanguage.googleapis.com"
    tutor_daily_free: int = 10
    tutor_daily_premium: int = 50
    tutor_max_history: int = 12  # earlier messages of the conversation sent with a new question

    # Forgot password: emailed single-use link to {public_base_url}/reset-password?token=...
    password_reset_ttl_min: int = 30
    password_reset_per_hour: int = 3  # reset emails per account per hour (extra requests are silently dropped)
    # Outgoing email (SMTP). Without SMTP_HOST the email, reset link included, is written to the API log
    # instead: fine on a dev machine, never in production.
    smtp_host: str | None = None
    smtp_port: int = 587
    smtp_username: str | None = None
    smtp_password: str | None = None
    smtp_security: Literal["starttls", "ssl", "none"] = "starttls"
    smtp_from: str = "LYDATA <no-reply@localhost>"
    # Premium orders (owner request 2026-12-03): every new order and every "I have transferred" is also emailed.
    # ADMIN_NOTIFY_EMAILS = comma-separated list or JSON list; empty = the email of every active admin account.
    # A plain string (not list[str]): pydantic-settings would try to JSON-decode a list from the environment.
    admin_notify_emails: str = ""
    # Premium end dates (services/premium_lifecycle.py): minutes between two runs of the reminder / close job
    # inside the API process. 0 = off (tests).
    premium_job_minutes: int = 30

    def notify_emails(self) -> list[str]:
        """ADMIN_NOTIFY_EMAILS as a list (comma-separated, or a JSON list), duplicates and blanks dropped."""
        raw = self.admin_notify_emails.strip()
        if raw.startswith("["):
            import json

            items = [str(v) for v in json.loads(raw)]
        else:
            items = raw.split(",")
        return list(dict.fromkeys(v.strip() for v in items if v.strip()))

    # Premium checkout by bank transfer (decision 2026-12-01): the learner picks one of the center's bank
    # accounts, scans the VietQR code (amount + order code prefilled) and transfers; an admin confirms the
    # money arrived (/admin/payments) and Premium is extended. Accounts as JSON in PAYMENT_BANKS, e.g.
    # [{"code":"ACB","name":"ACB","bin":"970416","account_no":"123456789","account_name":"NGUYEN VAN A"}]
    # (bin = the bank's 6-digit NAPAS/VietQR id). Empty list = checkout off.
    # Default: the center's MB Bank account (decision 2026-12-02); PAYMENT_BANKS in .env overrides it.
    payment_banks: list[dict[str, str]] = Field(default_factory=lambda: [dict(b) for b in DEFAULT_PAYMENT_BANKS])
    @field_validator("payment_banks", mode="before")
    @classmethod
    def _default_banks(cls, value: object) -> object:
        # docker compose passes PAYMENT_BANKS=[] when the variable is unset, and .env.example ships '[]':
        # both mean "not configured", so fall back to the center's default account instead of no account.
        if value in (None, "", "[]") or value == []:
            return [dict(b) for b in DEFAULT_PAYMENT_BANKS]
        return value

    payment_order_ttl_hours: int = 48  # an unpaid order stops being payable after this
    payment_code_prefix: str = "LYD"  # transfer memo: prefix + 6 characters, e.g. LYD7K2QXM
    # Student price (decision 2026-12-02): the learner proves a school email with a 6-digit code sent to it.
    student_otp_ttl_sec: int = 60  # the code expires after 1 minute
    student_otp_max_attempts: int = 5  # wrong codes before a new one must be requested
    student_otp_per_hour: int = 5  # codes per learner per hour
    student_verified_ttl_min: int = 30  # a verified email can be used for an order this long
    # School domains that do not end in .edu / .edu.xx / .ac.xx, e.g. ["st.example.vn"] (suffix match).
    student_email_extra_domains: list[str] = []
    # Google Sheet follow-up (decision 2026-12-02): every order event is POSTed as JSON to a Google Apps
    # Script web app that writes one row per order (docs/google-sheet-orders.md). Empty URL = off.
    google_sheet_webhook_url: str | None = None
    google_sheet_secret: str | None = None  # sent in the body; the script rejects other requests
    # Sanity (architecture.md §12): "sanity" = lesson, quiz, topic title/description come from Sanity
    # (webhook + `python -m app.cli sync-sanity`); "git" (default) = only from problems/ via sync_problems.py.
    content_source: str = "git"
    sanity_project_id: str = "1tukyhzu"
    sanity_dataset: str = "production"
    sanity_read_token: str | None = None  # Viewer token: reads private.* documents (lesson, quiz answers)
    sanity_webhook_secret: str | None = None  # secret of the Sanity webhook (signature check)


@lru_cache
def get_settings() -> Settings:
    return Settings()


def sync_database_url(url: str) -> str:
    """SQLAlchemy URL for the synchronous psycopg driver (Alembic)."""
    for prefix in ("postgresql+asyncpg://", "postgresql+psycopg://", "postgresql://", "postgres://"):
        if url.startswith(prefix):
            return "postgresql+psycopg://" + url[len(prefix) :]
    raise ValueError(f"DATABASE_URL must be a PostgreSQL URL, got {url.split('://')[0]}://...")


def libpq_url(url: str) -> str:
    """Plain libpq URL (psycopg.connect) from any SQLAlchemy PostgreSQL URL."""
    return "postgresql://" + sync_database_url(url)[len("postgresql+psycopg://") :]


def async_database_url(url: str) -> str:
    """SQLAlchemy URL for the async asyncpg driver (the API)."""
    return "postgresql+asyncpg://" + sync_database_url(url)[len("postgresql+psycopg://") :]
