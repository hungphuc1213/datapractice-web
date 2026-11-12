# apps/worker/tests/test_sandbox.py
"""DockerSandbox with a fake docker client: limits, and every way a container can end."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import pytest

from worker.config import WorkerSettings
from worker.sandbox import DockerSandbox, container_options, limits_for


class FakeContainer:
    def __init__(self, opts: dict[str, Any], scenario: str) -> None:
        self.opts = opts
        self.scenario = scenario
        self.killed = False
        self.removed = False
        self.attrs: dict[str, Any] = {"State": {"OOMKilled": scenario == "oom"}}

    def _out(self) -> Path:
        return next(Path(host) for host, bind in self.opts["volumes"].items() if bind["bind"] == "/out")

    def wait(self, timeout: float) -> dict[str, int]:
        self.wait_timeout = timeout
        out = self._out()
        if self.scenario == "hang":
            raise TimeoutError("read timed out")
        if self.scenario == "ok":
            (out / "meta.json").write_text(json.dumps({"status": "ok", "error": None, "runtime_ms": 42}))
            (out / "result.arrow").write_bytes(b"arrow")
        elif self.scenario == "ok_no_result":
            (out / "meta.json").write_text(json.dumps({"status": "ok", "runtime_ms": 1}))
        elif self.scenario == "re":
            (out / "meta.json").write_text(json.dumps({"status": "re", "error": "division by zero", "runtime_ms": 7}))
        elif self.scenario == "bad_meta":
            (out / "meta.json").write_text("{not json")
        return {"StatusCode": 0 if self.scenario.startswith("ok") else 1}

    def reload(self) -> None:
        pass

    def kill(self) -> None:
        self.killed = True

    def remove(self, force: bool = False) -> None:
        self.removed = force

    def logs(self, tail: int) -> bytes:
        return b"crash log"


class FakeClient:
    def __init__(self, scenario: str) -> None:
        self.scenario = scenario
        self.created: list[FakeContainer] = []
        self.containers = self

    def run(self, **opts: Any) -> FakeContainer:
        if self.scenario == "no_image":
            raise RuntimeError("image not found")
        container = FakeContainer(opts, self.scenario)
        self.created.append(container)
        return container


@pytest.fixture
def lim() -> Any:
    return limits_for("sql", 3, WorkerSettings(database_url="postgresql://x/y"))


@pytest.fixture
def dirs(tmp_path: Path) -> tuple[Path, Path, Path]:
    job, data = tmp_path / "job", tmp_path / "data"
    job.mkdir()
    data.mkdir()
    return job, data, tmp_path / "out"


def test_container_options_lock_everything_down(lim: Any, dirs: tuple[Path, Path, Path]) -> None:
    job, data, out = dirs
    opts = container_options("sql", job, data, out, lim)
    assert opts["network_mode"] == "none"
    assert opts["read_only"] is True
    assert opts["user"] == "10001"
    assert opts["cap_drop"] == ["ALL"]
    assert opts["security_opt"] == ["no-new-privileges"]
    assert opts["mem_limit"] == opts["memswap_limit"] == "512m"
    assert opts["nano_cpus"] == 1_000_000_000
    assert opts["pids_limit"] == 64
    assert opts["tmpfs"] == {"/tmp": "rw,size=192m"}
    assert opts["volumes"][str(job)] == {"bind": "/job", "mode": "ro"}
    assert opts["volumes"][str(data)] == {"bind": "/data", "mode": "ro"}
    assert opts["volumes"][str(out)] == {"bind": "/out", "mode": "rw"}
    assert opts["command"][-2:] == ["--timeout", "3.0"]
    assert opts["image"] == lim.image


def test_unknown_problem_type_has_no_sandbox() -> None:
    with pytest.raises(NotImplementedError):
        limits_for("excel", 3, WorkerSettings(database_url="postgresql://x/y"))


@pytest.mark.parametrize(
    ("scenario", "status", "error", "has_result"),
    [
        ("ok", "ok", None, True),
        ("re", "re", "division by zero", False),
        ("hang", "tle", "Time limit exceeded.", False),
        ("oom", "mle", "Memory limit exceeded.", False),
        ("bad_meta", "se", None, False),
        ("ok_no_result", "se", None, False),
        ("missing_meta", "se", None, False),
    ],
)
def test_outcomes(
    scenario: str, status: str, error: str | None, has_result: bool, lim: Any, dirs: tuple[Path, Path, Path]
) -> None:
    client = FakeClient(scenario)
    result = DockerSandbox(client).run("sql", *dirs, lim)
    assert (result.status, result.error, result.result_path is not None) == (status, error, has_result)
    container = client.created[0]
    assert container.removed  # never leave a container behind
    assert container.wait_timeout == lim.timeout_s + lim.overhead_s
    assert container.killed == (scenario == "hang")
    if scenario == "ok":
        assert result.runtime_ms == 42


def test_docker_failure_is_system_error(lim: Any, dirs: tuple[Path, Path, Path]) -> None:
    result = DockerSandbox(FakeClient("no_image")).run("sql", *dirs, lim)
    assert result.status == "se" and result.error is None
