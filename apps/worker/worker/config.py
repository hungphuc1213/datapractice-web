# apps/worker/worker/config.py
"""Worker settings from environment / repo .env (architecture §10)."""

from __future__ import annotations

from functools import lru_cache
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

_REPO_ENV = Path(__file__).resolve().parents[3] / ".env"  # apps/worker/worker/config.py -> repo


class WorkerSettings(BaseSettings):
    model_config = SettingsConfigDict(env_file=(_REPO_ENV, ".env"), env_file_encoding="utf-8", extra="ignore")

    database_url: str = "postgresql+asyncpg://practice:practice@localhost:5432/practice"
    redis_url: str = "redis://localhost:6379/0"

    # Grading bucket (read-only). For local dev without MinIO set GRADING_DATA_DIR to the sync
    # build output (build/practice-grading): files are then read in place, no download.
    s3_endpoint: str | None = "http://localhost:9000"
    s3_region: str = "auto"
    s3_grading_bucket: str = "practice-grading"
    s3_grading_key_id: str | None = None
    s3_grading_key_secret: str | None = None
    grading_data_dir: str | None = None
    grader_cache_dir: str = str(Path.home() / ".cache" / "practice-grader")

    # Sandbox (architecture §7)
    sandbox_image_sql: str = "practice-sandbox-sql:latest"
    sandbox_image_python: str = "practice-sandbox-python:latest"
    sandbox_runtime: str = "runc"  # runsc (gVisor) on the production worker host
    sandbox_memory_mb: int = 512
    sandbox_cpus: float = 1.0
    sandbox_pids: int = 64
    sandbox_tmp_mb_sql: int = 192
    sandbox_tmp_mb_python: int = 64
    sandbox_overhead_s_sql: float = 5.0  # PostgreSQL start-up inside the container
    sandbox_overhead_s_python: float = 2.0

    worker_concurrency: int = 2
    job_timeout_s: int = 600
    stored_output_rows: int = 200  # learner output kept for visible tests (architecture §6)


@lru_cache
def get_settings() -> WorkerSettings:
    return WorkerSettings()


def libpq_url(url: str) -> str:
    """psycopg connection string from the shared DATABASE_URL (asyncpg / psycopg / plain)."""
    for prefix in ("postgresql+asyncpg://", "postgresql+psycopg://", "postgres://"):
        if url.startswith(prefix):
            return "postgresql://" + url[len(prefix) :]
    return url
