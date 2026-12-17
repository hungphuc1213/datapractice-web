# packages/grader/grader/cli.py
"""`grader-run` entrypoint used by the sandbox images (architecture §7).

    grader-run --type sql|python|excel|git|pbi --job /job --data /data --out /out [--timeout SECONDS]

Inputs (read-only mounts):
  /job/code          learner code (UTF-8); excel: answer JSON {"B2": "=...", ...}
  /job/tables.json   {table: {column: POSTGRES_TYPE}} for this problem
  /job/excel.json    excel only: {"template": <template.json object>, "target_cells": ["A1:B6"]}
  /job/function.json python pyfunc mode only: checker.function (entry, args, catch, ...)
  /job/git.json      git only: checker.git (the repository checks); /data/setup.csv builds the start repo
  /data/<table>.csv  input of ONE test (never expected output)
Outputs (/out, tmpfs):
  /out/result.arrow  normalized result (only when status == "ok")
  /out/meta.json     {"status": "ok"|"ce"|"re"|"tle", "error": str|null, "runtime_ms": int}

--timeout is the problem's timeout_s: SQL uses it as statement_timeout, Python as its alarm, Excel as the
engine (Node) time limit. A query
stopped by it reports "tle". The worker also kills the container after timeout + start-up overhead.

For SQL the process starts its own throwaway PostgreSQL cluster (grader.sql.pg_server; copied from
GRADER_PG_TEMPLATE in the sandbox image), Unix socket only, and stops it before exiting.

Exit code 0 whenever meta.json was written (including ce/re). Any other exit code, or a missing
/ invalid meta.json, means an infrastructure problem: the worker maps it to SE. TLE/MLE are
detected by the worker (container killed / OOMKilled), not here.
"""

from __future__ import annotations

import argparse
import errno
import json
import sys
import time
import traceback
from collections.abc import Sequence
from pathlib import Path

from grader.io import META_FILE, RESULT_FILE, write_result_arrow
from grader.runners import MAX_OUTPUT_ROWS, OutputTooLargeError, UserCodeError
from grader.spec import validate_tables_schema

CODE_FILE = "code"
TABLES_FILE = "tables.json"
EXCEL_FILE = "excel.json"
FUNCTION_FILE = "function.json"  # python pyfunc mode: checker.function (entry, args, ...)
GIT_FILE = "git.json"  # git: checker.git (checks)
MAX_OUTPUT_BYTES = 16 * 1024 * 1024
MAX_ERROR_CHARS = 2000
EXIT_OK = 0
EXIT_INTERNAL_ERROR = 3


def _write_meta(out_dir: Path, status: str, error: str | None, runtime_ms: int) -> None:
    payload = {
        "status": status,
        "error": None if error is None else error[:MAX_ERROR_CHARS],
        "runtime_ms": runtime_ms,
    }
    (out_dir / META_FILE).write_text(json.dumps(payload, ensure_ascii=False), encoding="utf-8")


def _parse_args(argv: Sequence[str] | None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(prog="grader-run", description="Run learner code for one test.")
    parser.add_argument("--type", required=True, choices=["sql", "python", "excel", "git", "pbi"], dest="problem_type")
    parser.add_argument("--job", required=True, type=Path, help="dir with `code` and `tables.json`")
    parser.add_argument("--data", required=True, type=Path, help="dir with <table>.csv of one test")
    parser.add_argument("--out", required=True, type=Path, help="writable output dir")
    parser.add_argument("--timeout", type=float, default=None, help="problem timeout_s (seconds)")
    return parser.parse_args(argv)


def run(problem_type: str, job_dir: Path, data_dir: Path, out_dir: Path, timeout_s: float | None = None) -> int:
    """Execute one test and write meta.json (+ result.arrow). Returns the process exit code."""
    tables = validate_tables_schema(json.loads((job_dir / TABLES_FILE).read_text(encoding="utf-8")))
    started = time.perf_counter()

    def elapsed_ms() -> int:
        return int((time.perf_counter() - started) * 1000)

    try:
        code = (job_dir / CODE_FILE).read_bytes().decode("utf-8")
    except UnicodeDecodeError:
        _write_meta(out_dir, "ce", "Code must be UTF-8 text.", elapsed_ms())
        return EXIT_OK

    try:
        if problem_type == "sql":
            from grader.runners.sql import run_sql

            result = run_sql(code, tables, data_dir, max_rows=MAX_OUTPUT_ROWS, timeout_s=timeout_s)
        elif problem_type == "excel":
            from grader.runners.excel import run_excel

            excel = json.loads((job_dir / EXCEL_FILE).read_text(encoding="utf-8"))
            result = run_excel(
                code,
                tables,
                data_dir,
                json.dumps(excel["template"]),
                list(excel["target_cells"]),
                max_rows=MAX_OUTPUT_ROWS,
                timeout_s=timeout_s,
            )
        elif problem_type == "git":
            from grader.runners.git import run_git

            git = json.loads((job_dir / GIT_FILE).read_text(encoding="utf-8"))
            result = run_git(code, tables, data_dir, git, max_rows=MAX_OUTPUT_ROWS, timeout_s=timeout_s)
        elif problem_type == "pbi":  # DAX / Power Query, interpreted (decision 2026-12-16)
            from grader.runners.pbi import run_pbi
            from grader.spec import PbiSpec

            spec = PbiSpec.model_validate(json.loads((job_dir / "pbi.json").read_text(encoding="utf-8")))
            result = run_pbi(code, tables, data_dir, spec, max_rows=MAX_OUTPUT_ROWS, timeout_s=timeout_s)
        elif (job_dir / FUNCTION_FILE).is_file():  # python "pyfunc" mode: call a plain function
            from grader.runners.function import run_function

            function = json.loads((job_dir / FUNCTION_FILE).read_text(encoding="utf-8"))
            result = run_function(code, tables, data_dir, function, max_rows=MAX_OUTPUT_ROWS, timeout_s=timeout_s)
        else:
            from grader.runners.python import run_solve

            result = run_solve(code, tables, data_dir, max_rows=MAX_OUTPUT_ROWS, timeout_s=timeout_s)
    except UserCodeError as exc:
        status = exc.status if exc.status in ("ce", "tle") else "re"
        _write_meta(out_dir, status, exc.message, elapsed_ms())
        return EXIT_OK
    runtime_ms = elapsed_ms()

    result_path = out_dir / RESULT_FILE
    try:
        write_result_arrow(result, result_path)
        if result_path.stat().st_size > MAX_OUTPUT_BYTES:
            raise OutputTooLargeError()
    except OSError as exc:
        if exc.errno not in (errno.ENOSPC, errno.EFBIG):
            raise  # not a size problem: infrastructure error => SE
        result_path.unlink(missing_ok=True)
        _write_meta(out_dir, "re", "output_too_large: the result is larger than 16 MB.", runtime_ms)
        return EXIT_OK
    except OutputTooLargeError:
        result_path.unlink(missing_ok=True)
        _write_meta(out_dir, "re", "output_too_large: the result is larger than 16 MB.", runtime_ms)
        return EXIT_OK

    _write_meta(out_dir, "ok", None, runtime_ms)
    return EXIT_OK


def main(argv: Sequence[str] | None = None) -> int:
    args = _parse_args(argv)
    try:
        return run(args.problem_type, args.job, args.data, args.out, args.timeout)
    except Exception:
        # Infrastructure / configuration failure: no meta.json => worker reports SE.
        traceback.print_exc(file=sys.stderr)
        return EXIT_INTERNAL_ERROR


if __name__ == "__main__":
    raise SystemExit(main())
