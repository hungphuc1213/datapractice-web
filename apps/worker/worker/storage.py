# apps/worker/worker/storage.py
"""Read test inputs + expected outputs from the GRADING bucket, cached locally by key.

Keys come from `problem_tests` (written by scripts/sync_problems.py):
  data_key      problems/<slug>/<version>/tests/<test_id>/input/   (+ <table>.csv)
  expected_key  problems/<slug>/<version>/tests/<test_id>/expected.arrow
Keys contain the problem version, and a version never changes once built, so a cached file never
goes stale: download once, reuse forever (delete the cache dir to reclaim space).
"""

from __future__ import annotations

import os
import threading
import uuid
from collections.abc import Iterable
from pathlib import Path
from typing import Protocol

from worker.config import WorkerSettings


class GradingDataMissing(Exception):
    """A key referenced by problem_tests is not in the bucket (sync/upload problem => SE)."""


class GradingStore(Protocol):
    def test_input_dir(self, data_key: str, tables: Iterable[str]) -> Path: ...
    def expected_path(self, expected_key: str) -> Path: ...


def _safe_join(root: Path, key: str) -> Path:
    path = (root / key).resolve()
    if root.resolve() not in path.parents:
        raise ValueError(f"key escapes the storage root: {key!r}")
    return path


class LocalGradingStore:
    """Files laid out like the bucket, e.g. build/practice-grading (local dev, tests)."""

    def __init__(self, root: Path) -> None:
        self.root = root.resolve()

    def test_input_dir(self, data_key: str, tables: Iterable[str]) -> Path:
        directory = _safe_join(self.root, data_key)
        for table in tables:
            if not (directory / f"{table}.csv").is_file():
                raise GradingDataMissing(f"{data_key}{table}.csv")
        return directory

    def expected_path(self, expected_key: str) -> Path:
        path = _safe_join(self.root, expected_key)
        if not path.is_file():
            raise GradingDataMissing(expected_key)
        return path


class S3GradingStore:
    """Downloads from S3/MinIO/R2 into `cache_dir` (atomic rename, safe across worker threads)."""

    def __init__(self, settings: WorkerSettings, client: object | None = None) -> None:
        if client is None:
            import boto3

            client = boto3.client(
                "s3",
                endpoint_url=settings.s3_endpoint,
                region_name=settings.s3_region,
                aws_access_key_id=settings.s3_grading_key_id,
                aws_secret_access_key=settings.s3_grading_key_secret,
            )
        self.client = client
        self.bucket = settings.s3_grading_bucket
        self.cache = Path(settings.grader_cache_dir).resolve()
        self._lock = threading.Lock()

    def _fetch(self, key: str) -> Path:
        target = _safe_join(self.cache, key)
        if target.is_file():
            return target
        with self._lock:  # one download per key at a time
            if target.is_file():
                return target
            target.parent.mkdir(parents=True, exist_ok=True)
            tmp = target.with_name(f".{target.name}.{uuid.uuid4().hex}.part")
            try:
                self.client.download_file(self.bucket, key, str(tmp))  # type: ignore[attr-defined]
            except Exception as exc:
                tmp.unlink(missing_ok=True)
                code = getattr(exc, "response", {}).get("Error", {}).get("Code")
                if code in {"404", "NoSuchKey", "NotFound"}:
                    raise GradingDataMissing(key) from exc
                raise
            os.replace(tmp, target)
        return target

    def test_input_dir(self, data_key: str, tables: Iterable[str]) -> Path:
        files = [self._fetch(f"{data_key}{table}.csv") for table in tables]
        return files[0].parent if files else _safe_join(self.cache, data_key)

    def expected_path(self, expected_key: str) -> Path:
        return self._fetch(expected_key)


def make_store(settings: WorkerSettings) -> GradingStore:
    if settings.grading_data_dir:
        return LocalGradingStore(Path(settings.grading_data_dir))
    return S3GradingStore(settings)
