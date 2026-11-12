# apps/worker/worker/sandbox.py
"""The ONLY place that starts Docker containers (architecture §7).

One container per test, removed right after. The container gets the learner code (/job, ro), the
input of ONE test (/data, ro) and an empty output dir (/out). It never sees the expected output.

Outcome mapping:
  meta.json status ok/ce/re/tle          -> as reported by grader-run
  wall clock > timeout_s + overhead       -> container killed      -> tle
  container OOMKilled                     -> mle
  anything else (no meta, crash, Docker)  -> se (infrastructure, never the learner's fault)
"""

from __future__ import annotations

import json
import logging
import os
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Literal

from worker.config import WorkerSettings

log = logging.getLogger(__name__)

SandboxStatus = Literal["ok", "ce", "re", "tle", "mle", "se"]
_META_STATUSES = {"ok", "ce", "re", "tle"}
SANDBOX_UID = "10001"


@dataclass(frozen=True)
class SandboxResult:
    status: SandboxStatus
    error: str | None  # learner-facing message (ce/re/tle); internal detail is only logged
    runtime_ms: int
    result_path: Path | None  # /out/result.arrow on the host when status == "ok"


@dataclass(frozen=True)
class SandboxLimits:
    image: str
    timeout_s: float
    overhead_s: float
    memory_mb: int
    cpus: float
    pids: int
    tmp_mb: int
    runtime: str


def limits_for(problem_type: str, timeout_s: float, settings: WorkerSettings) -> SandboxLimits:
    if problem_type == "sql":
        image, tmp_mb, overhead = (
            settings.sandbox_image_sql,
            settings.sandbox_tmp_mb_sql,
            settings.sandbox_overhead_s_sql,
        )
    elif problem_type == "python":
        image, tmp_mb = settings.sandbox_image_python, settings.sandbox_tmp_mb_python
        overhead = settings.sandbox_overhead_s_python
    else:
        raise NotImplementedError(f"no sandbox for problem type {problem_type!r} yet")
    return SandboxLimits(
        image=image,
        timeout_s=float(timeout_s),
        overhead_s=overhead,
        memory_mb=settings.sandbox_memory_mb,
        cpus=settings.sandbox_cpus,
        pids=settings.sandbox_pids,
        tmp_mb=tmp_mb,
        runtime=settings.sandbox_runtime,
    )


def container_options(
    problem_type: str, job_dir: Path, data_dir: Path, out_dir: Path, lim: SandboxLimits
) -> dict[str, Any]:
    """Keyword arguments for docker `containers.run` (kept separate so tests can check every limit)."""
    return {
        "image": lim.image,
        "command": [
            "--type",
            problem_type,
            "--job",
            "/job",
            "--data",
            "/data",
            "--out",
            "/out",
            "--timeout",
            str(lim.timeout_s),
        ],
        "detach": True,
        "network_mode": "none",
        "read_only": True,
        "user": SANDBOX_UID,
        "cap_drop": ["ALL"],
        "security_opt": ["no-new-privileges"],
        "mem_limit": f"{lim.memory_mb}m",
        "memswap_limit": f"{lim.memory_mb}m",  # no swap
        "nano_cpus": int(lim.cpus * 1_000_000_000),
        "pids_limit": lim.pids,
        "tmpfs": {"/tmp": f"rw,size={lim.tmp_mb}m"},
        "volumes": {
            str(job_dir): {"bind": "/job", "mode": "ro"},
            str(data_dir): {"bind": "/data", "mode": "ro"},
            str(out_dir): {"bind": "/out", "mode": "rw"},
        },
        "runtime": lim.runtime,
        "labels": {"practice.role": "sandbox"},
    }


class DockerSandbox:
    """Runs grader-run in a fresh container. `client` is a docker.DockerClient (injected in tests)."""

    def __init__(self, client: Any | None = None) -> None:
        if client is None:
            import docker

            client = docker.from_env()
        self.client = client

    def run(self, problem_type: str, job_dir: Path, data_dir: Path, out_dir: Path, lim: SandboxLimits) -> SandboxResult:
        out_dir.mkdir(parents=True, exist_ok=True)
        if os.name == "posix":
            out_dir.chmod(0o777)  # the sandbox user (uid 10001) must be able to write here
        started = time.monotonic()
        container = None
        try:
            container = self.client.containers.run(**container_options(problem_type, job_dir, data_dir, out_dir, lim))
            try:
                status = container.wait(timeout=lim.timeout_s + lim.overhead_s)
            except Exception:  # requests ReadTimeout / ConnectionError: still running -> kill
                self._kill(container)
                return SandboxResult("tle", "Time limit exceeded.", _elapsed(started), None)
            container.reload()
            state = container.attrs.get("State", {})
            if state.get("OOMKilled"):
                return SandboxResult("mle", "Memory limit exceeded.", _elapsed(started), None)
            exit_code = status.get("StatusCode") if isinstance(status, dict) else None
            return self._read_meta(out_dir, exit_code, container, started)
        except Exception:
            log.exception("sandbox failed (image=%s)", lim.image)
            return SandboxResult("se", None, _elapsed(started), None)
        finally:
            if container is not None:
                try:
                    container.remove(force=True)
                except Exception:
                    log.warning("could not remove sandbox container", exc_info=True)

    @staticmethod
    def _kill(container: Any) -> None:
        try:
            container.kill()
        except Exception:
            log.warning("could not kill sandbox container", exc_info=True)

    @staticmethod
    def _read_meta(out_dir: Path, exit_code: int | None, container: Any, started: float) -> SandboxResult:
        meta_path = out_dir / "meta.json"
        try:
            meta = json.loads(meta_path.read_text(encoding="utf-8"))
            status = meta["status"]
            if status not in _META_STATUSES:
                raise ValueError(f"unknown status {status!r}")
        except Exception:
            try:
                tail = container.logs(tail=20).decode("utf-8", "replace")
            except Exception:
                tail = "<no logs>"
            log.error("sandbox wrote no valid meta.json (exit=%s): %s", exit_code, tail)
            return SandboxResult("se", None, _elapsed(started), None)
        runtime_ms = int(meta.get("runtime_ms") or _elapsed(started))
        if status == "ok":
            result = out_dir / "result.arrow"
            if not result.is_file():
                log.error("sandbox status ok but result.arrow is missing")
                return SandboxResult("se", None, runtime_ms, None)
            return SandboxResult("ok", None, runtime_ms, result)
        return SandboxResult(status, meta.get("error"), runtime_ms, None)


def _elapsed(started: float) -> int:
    return int((time.monotonic() - started) * 1000)
