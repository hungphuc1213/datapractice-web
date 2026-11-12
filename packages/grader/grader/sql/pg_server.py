# packages/grader/grader/sql/pg_server.py
"""PostgreSQL server used by the SQL runner (architecture §7).

Two ways to get a server, picked by `default_server()`:

1. GRADER_PG_DSN is set -> use that existing server (admin connection string). Typical for local
   development on Windows/macOS: `docker compose up -d postgres`. The DSN's user needs CREATEDB and
   CREATEROLE (the compose superuser `practice` is fine). Never point it at a production database.
2. Otherwise -> start a private, throwaway cluster (`EphemeralPostgres`) on a Unix socket in a temp
   directory, no TCP listener. This is what the sandbox image does (one cluster per container,
   copied from GRADER_PG_TEMPLATE for a fast start) and what CI / Linux dev machines do.

Every run then gets its own scratch database + login role (see grader.runners.sql), dropped after
the run, so runs never see each other's data.
"""

from __future__ import annotations

import atexit
import contextlib
import glob
import os
import shutil
import subprocess
import tempfile
import threading
from dataclasses import dataclass
from pathlib import Path
from typing import Any

ENV_DSN = "GRADER_PG_DSN"  # admin DSN of an existing server
ENV_BIN = "GRADER_PG_BIN"  # directory with initdb / pg_ctl (default: PATH, then /usr/lib/postgresql/*/bin)
ENV_TEMPLATE = "GRADER_PG_TEMPLATE"  # pre-initialized data directory to copy instead of running initdb

SUPERUSER = "grader"
_START_TIMEOUT_S = 30

# Settings for the throwaway cluster: no durability (data is disposable), small memory footprint,
# Unix socket only. Learner limits (statement_timeout, read-only) are set per connection.
_EPHEMERAL_SETTINGS: dict[str, str] = {
    "listen_addresses": "''",
    "fsync": "off",
    "synchronous_commit": "off",
    "full_page_writes": "off",
    "max_connections": "20",
    "shared_buffers": "32MB",
    "max_wal_size": "64MB",
    "log_min_messages": "warning",
}


class PgServerError(RuntimeError):
    """No usable PostgreSQL server (infrastructure / configuration problem, never the learner's)."""


@dataclass(frozen=True)
class PgServer:
    """Where to connect as admin. `conninfo` is a libpq connection string."""

    conninfo: str

    def connect(self, **kwargs: Any) -> Any:
        """psycopg connection; keyword arguments override fields of `conninfo` (dbname, user, ...)."""
        import psycopg

        return psycopg.connect(self.conninfo, **kwargs)


def _find_pg_bin() -> Path:
    candidates: list[Path] = []
    if os.environ.get(ENV_BIN):
        candidates.append(Path(os.environ[ENV_BIN]))
    on_path = shutil.which("pg_ctl")
    if on_path:
        candidates.append(Path(on_path).parent)
    candidates += [Path(p) for p in sorted(glob.glob("/usr/lib/postgresql/*/bin"), reverse=True)]
    for directory in candidates:
        if (directory / "pg_ctl").exists() and (directory / "initdb").exists():
            return directory
    raise PgServerError(
        "PostgreSQL binaries (initdb, pg_ctl) not found. Install PostgreSQL 16, set GRADER_PG_BIN, "
        f"or point {ENV_DSN} at a running server (e.g. `docker compose up -d postgres`)."
    )


def _run(cmd: list[str], **kwargs: Any) -> None:
    result = subprocess.run(cmd, capture_output=True, text=True, check=False, **kwargs)
    if result.returncode != 0:
        detail = (result.stderr or result.stdout).strip().splitlines()
        raise PgServerError(f"{Path(cmd[0]).name} failed: {detail[-1] if detail else result.returncode}")


class EphemeralPostgres:
    """A private PostgreSQL cluster in a temp dir, reachable only through its Unix socket."""

    def __init__(self, bin_dir: Path | None = None, template: Path | None = None) -> None:
        self.bin_dir = bin_dir
        self.template = template
        self.base: Path | None = None
        self.server: PgServer | None = None

    def start(self) -> PgServer:
        if os.name != "posix":
            raise PgServerError(f"an ephemeral PostgreSQL needs Linux/macOS; on Windows set {ENV_DSN}")
        if hasattr(os, "geteuid") and os.geteuid() == 0:
            raise PgServerError(f"PostgreSQL refuses to run as root; run as a normal user or set {ENV_DSN}")
        bin_dir = self.bin_dir or _find_pg_bin()
        self.base = Path(tempfile.mkdtemp(prefix="grader-pg-"))
        data = self.base / "data"
        if self.template is not None:
            shutil.copytree(self.template, data)
            data.chmod(0o700)
        else:
            _run(
                [
                    str(bin_dir / "initdb"),
                    "-D",
                    str(data),
                    "-U",
                    SUPERUSER,
                    "-A",
                    "trust",
                    "-E",
                    "UTF8",
                    "--locale=C",
                    "--no-sync",
                ]
            )
        options = " ".join(f"-c {k}={v}" for k, v in _EPHEMERAL_SETTINGS.items())
        options += f" -c unix_socket_directories={self.base}"
        _run(
            [
                str(bin_dir / "pg_ctl"),
                "-D",
                str(data),
                "-o",
                options,
                "-l",
                str(self.base / "server.log"),
                "-w",
                "-t",
                str(_START_TIMEOUT_S),
                "start",
            ]
        )
        self.server = PgServer(f"host={self.base} port=5432 user={SUPERUSER} dbname=postgres")
        return self.server

    def stop(self) -> None:
        if self.base is None:
            return
        with contextlib.suppress(Exception):
            bin_dir = self.bin_dir or _find_pg_bin()
            _run([str(bin_dir / "pg_ctl"), "-D", str(self.base / "data"), "-m", "immediate", "-w", "stop"])
        shutil.rmtree(self.base, ignore_errors=True)
        self.base = None
        self.server = None

    def __enter__(self) -> PgServer:
        return self.start()

    def __exit__(self, *_exc: object) -> None:
        self.stop()


_lock = threading.Lock()
_default: PgServer | None = None


def default_server() -> PgServer:
    """The process-wide server: GRADER_PG_DSN if set, else one ephemeral cluster (stopped at exit)."""
    global _default
    with _lock:
        if _default is not None:
            return _default
        dsn = os.environ.get(ENV_DSN, "").strip()
        if dsn:
            _default = PgServer(dsn)
            return _default
        template = os.environ.get(ENV_TEMPLATE, "").strip()
        cluster = EphemeralPostgres(template=Path(template) if template else None)
        _default = cluster.start()
        atexit.register(cluster.stop)
        return _default


def server_unavailable_reason() -> str | None:
    """None when default_server() can work here, else a one-line explanation (for scripts/tests)."""
    try:
        import psycopg  # noqa: F401
    except ImportError:
        return "psycopg is not installed (pip install 'psycopg[binary]')"
    if os.environ.get(ENV_DSN, "").strip():
        return None
    if os.name != "posix":
        return f"no PostgreSQL server: set {ENV_DSN} (e.g. docker compose up -d postgres)"
    if hasattr(os, "geteuid") and os.geteuid() == 0:
        return f"running as root: set {ENV_DSN} or run as a normal user"
    try:
        _find_pg_bin()
    except PgServerError as exc:
        return str(exc)
    return None
