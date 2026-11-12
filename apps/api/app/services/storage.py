# apps/api/app/services/storage.py
"""Read-only access to the PUBLIC bucket (visible data). The API never reads the grading bucket.

Two implementations:
  - S3PublicStorage: MinIO locally, Cloudflare R2 in production (S3_* settings)
  - LocalPublicStorage: a directory laid out like the bucket, e.g. build/practice-public produced by
    scripts/sync_problems.py (set PUBLIC_DATA_DIR for local dev without MinIO; used by tests)
"""

from __future__ import annotations

import csv
import io
from functools import lru_cache
from pathlib import Path
from typing import Protocol

from starlette.concurrency import run_in_threadpool

from app.core.config import Settings, get_settings
from app.schemas.catalog import TableData


class ObjectNotFound(Exception):
    pass


class PublicStorage(Protocol):
    async def read_text(self, key: str) -> str: ...


class LocalPublicStorage:
    def __init__(self, root: Path) -> None:
        self.root = root.resolve()

    async def read_text(self, key: str) -> str:
        path = (self.root / key).resolve()
        if self.root not in path.parents or not path.is_file():
            raise ObjectNotFound(key)
        return path.read_text(encoding="utf-8")


class S3PublicStorage:
    def __init__(self, settings: Settings) -> None:
        import boto3

        self.bucket = settings.s3_public_bucket
        self.client = boto3.client(
            "s3",
            endpoint_url=settings.s3_endpoint,
            region_name=settings.s3_region,
            aws_access_key_id=settings.s3_public_key_id,
            aws_secret_access_key=settings.s3_public_key_secret,
        )

    def _read(self, key: str) -> str:
        from botocore.exceptions import ClientError

        try:
            obj = self.client.get_object(Bucket=self.bucket, Key=key)
        except ClientError as exc:
            if exc.response.get("Error", {}).get("Code") in {"NoSuchKey", "404", "NotFound"}:
                raise ObjectNotFound(key) from exc
            raise
        body: bytes = obj["Body"].read()
        return body.decode("utf-8")

    async def read_text(self, key: str) -> str:
        return await run_in_threadpool(self._read, key)


@lru_cache
def _default_storage() -> PublicStorage:
    settings = get_settings()
    if settings.public_data_dir:
        return LocalPublicStorage(Path(settings.public_data_dir))
    return S3PublicStorage(settings)


def get_public_storage() -> PublicStorage:
    """FastAPI dependency (overridden in tests)."""
    return _default_storage()


def parse_csv(text: str, limit: int) -> TableData:
    """CSV -> TableData; empty cell = NULL; at most `limit` rows (truncated=True when cut)."""
    reader = csv.reader(io.StringIO(text))
    columns = next(reader, [])
    rows: list[list[str | None]] = []
    truncated = False
    for record in reader:
        if not record:
            continue
        if len(rows) >= limit:
            truncated = True
            break
        rows.append([None if v == "" else v for v in record])
    return TableData(columns=columns, rows=rows, truncated=truncated)
