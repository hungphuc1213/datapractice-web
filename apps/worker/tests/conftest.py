# apps/worker/tests/conftest.py
"""Worker test fixtures.

DB tests need a PostgreSQL server where the user may CREATE DATABASE (the compose `postgres`
service is fine). The suite creates and drops its own database `practice_worker_test`, applies
every migration of the API to it and syncs a one-problem catalog with scripts/sync_db.py.

  WORKER_TEST_DATABASE_URL  full URL of the test DB (default: DATABASE_URL, db -> practice_worker_test)

The sandbox is faked (FakeSandbox): no Docker needed except for tests marked `docker`.
"""

from __future__ import annotations

import importlib.util
import json
import os
import sys
import types
import uuid
from collections.abc import Callable, Iterator
from pathlib import Path
from typing import Any
from urllib.parse import urlsplit, urlunsplit

import pandas as pd
import pytest

WORKER_DIR = Path(__file__).resolve().parents[1]
REPO_ROOT = WORKER_DIR.parents[1]
MIGRATIONS = REPO_ROOT / "apps" / "api" / "alembic" / "versions"
sys.path.insert(0, str(REPO_ROOT / "scripts"))  # sync_db

from worker.config import WorkerSettings, libpq_url  # noqa: E402
from worker.sandbox import SandboxLimits, SandboxResult  # noqa: E402

TEST_DB_NAME = "practice_worker_test"
SLUG = "sql-001-revenue"
# "order_id" before "amount": jsonb would sort them (shorter key first); json keeps this order.
TABLES = {"orders": {"order_id": "INTEGER", "amount": "INTEGER"}}

# Expected output of each test (also what FakeSandbox returns for a correct answer).
EXPECTED: dict[str, pd.DataFrame] = {
    "visible": pd.DataFrame({"category": ["Books", "F&B", "Toys"], "total": [10, 20, 30]}),
    "hidden_1": pd.DataFrame({"category": ["Books"], "total": [99]}),
    "hidden_2": pd.DataFrame({"category": ["Toys"], "total": [7]}),
}
WEIGHTS = {"visible": 1, "hidden_1": 2, "hidden_2": 3}


def _test_database_url() -> str:
    explicit = os.environ.get("WORKER_TEST_DATABASE_URL")
    if explicit:
        return libpq_url(explicit)
    base = os.environ.get("DATABASE_URL") or WorkerSettings().database_url
    parts = urlsplit(libpq_url(base))
    return urlunsplit(parts._replace(path=f"/{TEST_DB_NAME}"))


def _load_migrations() -> list[Any]:
    """The API migration modules in revision order, without requiring alembic in the worker environment."""
    if "alembic" not in sys.modules:
        try:
            import alembic  # noqa: F401
        except ImportError:
            stub = types.ModuleType("alembic")
            stub.op = None  # type: ignore[attr-defined]
            sys.modules["alembic"] = stub
    modules = []
    for path in sorted(MIGRATIONS.glob("[0-9][0-9][0-9][0-9]_*.py")):
        spec = importlib.util.spec_from_file_location(f"migration_{path.stem}", path)
        assert spec and spec.loader
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        modules.append(module)
    return modules


def make_manifest() -> dict[str, Any]:
    prefix = f"problems/{SLUG}/v1"
    return {
        "schema_version": 2,
        "topics": {"joins-and-unions": {"slug": "joins-and-unions", "title": "Joins", "order": 1}},
        "problems": {
            SLUG: {
                "slug": SLUG,
                "version": "v1",
                "type": "sql",
                "title": "Revenue",
                "difficulty": "easy",
                "topic": "joins-and-unions",
                "tags": [],
                "statement_md": "# x",
                "starter": "SELECT",
                "checker_config": {"order_matters": False, "check_column_names": True, "float_tolerance": 1e-6},
                "tables_schema": TABLES,
                "visible_data_key": f"{prefix}/visible/",
                "timeout_s": 3,
                "is_published": True,
                "tests": [
                    {
                        "test_id": tid,
                        "hidden": tid != "visible",
                        "weight": WEIGHTS[tid],
                        "ord": i,
                        "data_key": f"{prefix}/tests/{tid}/input/",
                        "expected_key": f"{prefix}/tests/{tid}/expected.arrow",
                    }
                    for i, tid in enumerate(EXPECTED)
                ],
            }
        },
    }


@pytest.fixture(scope="session")
def database_url() -> Iterator[str]:
    psycopg = pytest.importorskip("psycopg")
    url = _test_database_url()
    admin_url = urlunsplit(urlsplit(url)._replace(path="/postgres"))
    try:
        with psycopg.connect(admin_url, autocommit=True, connect_timeout=3) as admin:
            admin.execute(f"DROP DATABASE IF EXISTS {TEST_DB_NAME} WITH (FORCE)")
            admin.execute(f"CREATE DATABASE {TEST_DB_NAME}")
    except psycopg.OperationalError as exc:
        pytest.skip(
            f"PostgreSQL not reachable for worker tests ({str(exc).strip().splitlines()[0]}); "
            "run `docker compose up -d postgres` or set WORKER_TEST_DATABASE_URL"
        )
    import sync_db

    with psycopg.connect(url, autocommit=True) as conn:
        for migration in _load_migrations():
            migration.op = types.SimpleNamespace(execute=conn.execute)  # migrations are plain SQL: op.execute only
            migration.upgrade()
    with psycopg.connect(url) as conn:
        sync_db.apply_manifest(conn, make_manifest())
    yield url
    with psycopg.connect(admin_url, autocommit=True) as admin:
        admin.execute(f"DROP DATABASE IF EXISTS {TEST_DB_NAME} WITH (FORCE)")


@pytest.fixture
def connect(database_url: str) -> Callable[[], Any]:
    import psycopg

    return lambda: psycopg.connect(database_url, autocommit=True)


@pytest.fixture(scope="session")
def grading_dir(tmp_path_factory: pytest.TempPathFactory) -> Path:
    """Fake grading bucket: input CSV + expected.arrow for every test."""
    from grader.io import write_result_arrow

    root = tmp_path_factory.mktemp("practice-grading")
    for tid, expected in EXPECTED.items():
        base = root / "problems" / SLUG / "v1" / "tests" / tid
        (base / "input").mkdir(parents=True)
        (base / "input" / "orders.csv").write_text("order_id,amount\n1,10\n2,20\n", encoding="utf-8")
        write_result_arrow(expected, base / "expected.arrow")
    return root


class FakeSandbox:
    """Stands in for DockerSandbox. Behaviour is chosen by the submitted code:

    CORRECT        every test returns its expected output
    HIDDEN_WRONG   visible correct, hidden tests wrong
    WRONG          every test wrong
    RE / CE / TLE / MLE   that status on every test
    SLOW_ONCE      container killed by the wall clock on the first try of each test (cold machine), then correct;  SLOW: on every try
    SE             always a system error;  SE_ONCE: system error on the first try of each test
    MANY_ROWS      visible output with 5 rows (truncation)
    """

    def __init__(self) -> None:
        self.calls: list[str] = []
        self.limits: list[SandboxLimits] = []
        self._seen: set[str] = set()

    def run(self, problem_type: str, job_dir: Path, data_dir: Path, out_dir: Path, lim: SandboxLimits) -> SandboxResult:
        from grader.io import write_result_arrow

        assert problem_type == "sql"
        assert not (job_dir / "expected.arrow").exists()  # expected output never enters the sandbox
        tables = json.loads((job_dir / "tables.json").read_text(encoding="utf-8"))
        assert list(tables["orders"]) == list(TABLES["orders"])  # column order must survive the DB
        test_id = data_dir.parent.name
        self.calls.append(test_id)
        self.limits.append(lim)
        code = (job_dir / "code").read_text(encoding="utf-8").strip()
        status_map = {
            "RE": ("re", "division by zero"),
            "CE": ("ce", 'syntax error at or near "SELEC"'),
            "TLE": ("tle", "Time limit exceeded."),
            "MLE": ("mle", "Memory limit exceeded."),
        }
        if code in status_map:
            status, error = status_map[code]
            return SandboxResult(status, error, 50, None)  # type: ignore[arg-type]
        if code == "SLOW" or (code == "SLOW_ONCE" and test_id not in self._seen):
            self._seen.add(test_id)
            return SandboxResult("tle", "Time limit exceeded.", int((lim.timeout_s + lim.overhead_s) * 1000) + 5, None)
        if code == "SE" or (code == "SE_ONCE" and test_id not in self._seen):
            self._seen.add(test_id)
            return SandboxResult("se", None, 5, None)
        if code in ("CORRECT", "SE_ONCE", "SLOW_ONCE") or (code == "HIDDEN_WRONG" and test_id == "visible"):
            df = EXPECTED[test_id]
        elif code == "MANY_ROWS":
            df = pd.DataFrame({"category": list("abcde"), "total": [1, 2, 3, 4, 5]})
        else:
            df = pd.DataFrame({"category": ["Nope"], "total": [0]})
        out_dir.mkdir(parents=True, exist_ok=True)
        write_result_arrow(df, out_dir / "result.arrow")
        return SandboxResult("ok", None, 10, out_dir / "result.arrow")


@pytest.fixture
def sandbox() -> FakeSandbox:
    return FakeSandbox()


@pytest.fixture
def deps(database_url: str, grading_dir: Path, connect: Callable[[], Any], sandbox: FakeSandbox) -> Any:
    from worker.grading import Deps
    from worker.storage import LocalGradingStore

    settings = WorkerSettings(database_url=database_url, grading_data_dir=str(grading_dir), stored_output_rows=3)
    return Deps(settings=settings, connect=connect, store=LocalGradingStore(grading_dir), sandbox=sandbox)


@pytest.fixture
def user_id(connect: Callable[[], Any]) -> uuid.UUID:
    """A fresh learner per test (clean progress)."""
    with connect() as conn:
        return conn.execute(
            "INSERT INTO users (email, password_hash) VALUES (%s, 'x') RETURNING id", (f"{uuid.uuid4().hex}@ex.com",)
        ).fetchone()[0]


@pytest.fixture
def submit(connect: Callable[[], Any], user_id: uuid.UUID) -> Callable[..., uuid.UUID]:
    """Insert a queued submission like the API does."""

    def _submit(code: str, mode: str = "submit") -> uuid.UUID:
        with connect() as conn:
            return conn.execute(
                "INSERT INTO submissions (user_id, problem_id, problem_version, mode, code) "
                "SELECT %s, id, version, %s, %s FROM problems WHERE slug = %s RETURNING id",
                (user_id, mode, code, SLUG),
            ).fetchone()[0]

    return _submit
