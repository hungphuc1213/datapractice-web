# apps/api/app/core/config.py
"""Settings from environment variables / .env (architecture §10)."""

from __future__ import annotations

from functools import lru_cache
from pathlib import Path

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

# Repo root .env (apps/api/app/core/config.py -> parents[4]), then a local apps/api/.env.
_REPO_ENV = Path(__file__).resolve().parents[4] / ".env"


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=(_REPO_ENV, ".env"), env_file_encoding="utf-8", extra="ignore")

    database_url: str = "postgresql+asyncpg://practice:practice@localhost:5432/practice"

    jwt_secret: str = Field(default="change-me-to-a-long-random-string", min_length=16)
    jwt_ttl_min: int = 720
    cookie_name: str = "practice_session"
    cookie_secure: bool = False  # True in production (HTTPS)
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
