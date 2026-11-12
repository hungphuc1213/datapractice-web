# apps/worker/tests/test_docker_sandbox.py
"""Real container run. Needs Docker + the image (from the repo root):
  docker build -f sandboxes/sql/Dockerfile -t practice-sandbox-sql .
Run with:  python -m pytest apps/worker/tests -m docker
"""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from worker.config import WorkerSettings
from worker.sandbox import DockerSandbox, limits_for

pytestmark = pytest.mark.docker

TABLES = {"t": {"id": "INTEGER", "name": "TEXT"}}


@pytest.fixture
def sandbox() -> DockerSandbox:
    docker = pytest.importorskip("docker")
    try:
        client = docker.from_env()
        client.images.get(WorkerSettings().sandbox_image_sql)
    except Exception as exc:
        pytest.skip(f"Docker or the sandbox image is not available: {exc}")
    return DockerSandbox(client)


def _job(tmp_path: Path, code: str) -> tuple[Path, Path, Path]:
    job, data = tmp_path / "job", tmp_path / "data"
    job.mkdir()
    data.mkdir()
    (job / "code").write_text(code, encoding="utf-8")
    (job / "tables.json").write_text(json.dumps(TABLES), encoding="utf-8")
    (data / "t.csv").write_text("id,name\n1,a\n2,b\n3,\n", encoding="utf-8")
    for path in (tmp_path, job, data):
        path.chmod(0o755)
    for path in (job / "code", job / "tables.json", data / "t.csv"):
        path.chmod(0o644)
    return job, data, tmp_path / "out"


def test_query_runs_in_sandbox(sandbox: DockerSandbox, tmp_path: Path) -> None:
    from grader.io import read_result_arrow
    from grader.normalize import frame_rows

    lim = limits_for("sql", 5, WorkerSettings())
    result = sandbox.run("sql", *_job(tmp_path, "SELECT count(*) AS n, count(name) AS named FROM t"), lim)
    assert result.status == "ok", result
    assert frame_rows(read_result_arrow(result.result_path)) == [(3, 2)]


def test_syntax_error_is_ce(sandbox: DockerSandbox, tmp_path: Path) -> None:
    lim = limits_for("sql", 5, WorkerSettings())
    result = sandbox.run("sql", *_job(tmp_path, "SELEC 1"), lim)
    assert result.status == "ce" and result.error


def test_no_network_and_read_only(sandbox: DockerSandbox, tmp_path: Path) -> None:
    lim = limits_for("sql", 5, WorkerSettings())
    result = sandbox.run("sql", *_job(tmp_path, "COPY t TO '/tmp/x.csv'"), lim)
    assert result.status in {"ce", "re"}  # blocked by the guard / read-only role
