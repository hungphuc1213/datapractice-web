# apps/worker/tests/test_sandbox.py
"""DockerSandbox with a fake docker client: limits, and every way a container can end."""

from __future__ import annotations

import json
import time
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
        if "mounts" in self.opts:  # volume mode: the test volume root is <tmp>/jobs
            m = next(m for m in self.opts["mounts"] if m["Target"] == "/out")
            return self.root / m["VolumeOptions"]["Subpath"]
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
        self.root = Path("/")  # set by volume-mode tests
        self.containers = self

    def run(self, **opts: Any) -> FakeContainer:
        if self.scenario == "no_image":
            raise RuntimeError("image not found")
        container = FakeContainer(opts, self.scenario)
        container.root = self.root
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
        limits_for("r", 3, WorkerSettings(database_url="postgresql://x/y"))


def test_excel_sandbox_limits() -> None:
    settings = WorkerSettings(database_url="postgresql://x/y")
    lim = limits_for("excel", 3, settings)
    assert lim.image == settings.sandbox_image_excel == "practice-sandbox-excel:latest"
    assert lim.overhead_s == settings.sandbox_overhead_s_excel
    assert lim.tmp_mb == settings.sandbox_tmp_mb_excel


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
    # Never leave a container behind (removed in the background, right after the result is read).
    for _ in range(200):
        if container.removed:
            break
        time.sleep(0.01)
    assert container.removed
    assert container.wait_timeout == lim.timeout_s + lim.overhead_s
    assert container.killed == (scenario == "hang")
    if scenario == "ok":
        assert result.runtime_ms == 42


def test_docker_failure_is_system_error(lim: Any, dirs: tuple[Path, Path, Path]) -> None:
    result = DockerSandbox(FakeClient("no_image")).run("sql", *dirs, lim)
    assert result.status == "se" and result.error is None


def test_volume_mode_mounts_only_this_jobs_subpaths(lim: Any, tmp_path: Path) -> None:
    root = tmp_path / "jobs"
    job, data, out = root / "grade-1" / "job", root / "grade-1" / "data", root / "grade-1" / "out"
    for d in (job, data):
        d.mkdir(parents=True)
    opts = container_options("sql", job, data, out, lim, volume="practice-jobs", volume_root=root)
    assert "volumes" not in opts
    assert opts["mounts"] == [
        {
            "Type": "volume",
            "Source": "practice-jobs",
            "Target": "/job",
            "ReadOnly": True,
            "VolumeOptions": {"Subpath": "grade-1/job"},
        },
        {
            "Type": "volume",
            "Source": "practice-jobs",
            "Target": "/data",
            "ReadOnly": True,
            "VolumeOptions": {"Subpath": "grade-1/data"},
        },
        {
            "Type": "volume",
            "Source": "practice-jobs",
            "Target": "/out",
            "ReadOnly": False,
            "VolumeOptions": {"Subpath": "grade-1/out"},
        },
    ]


def test_volume_mode_stages_input_outside_the_volume(lim: Any, tmp_path: Path) -> None:
    root = tmp_path / "jobs"
    job, out = root / "grade-1" / "job", root / "grade-1" / "out-visible"
    job.mkdir(parents=True)
    grading = tmp_path / "grading" / "visible"  # e.g. GRADING_DATA_DIR, not inside the volume
    grading.mkdir(parents=True)
    (grading / "t.csv").write_text("id\n1\n")
    client = FakeClient("ok")
    client.root = root
    result = DockerSandbox(client, volume="practice-jobs", volume_root=root).run("sql", job, grading, out, lim)
    assert result.status == "ok"
    data_mount = client.created[0].opts["mounts"][1]
    assert data_mount["Target"] == "/data" and data_mount["VolumeOptions"]["Subpath"].startswith("grade-1/data-")
    assert not list((root / "grade-1").glob("data-*"))  # staged copy removed afterwards
