# scripts/validate_problems.py
"""CI gate for problems/ (architecture §4.1, §9). No network, no DB.

Usage:
    python scripts/validate_problems.py problems/ [--only SLUG ...] [--allow-missing-engines] [-v]

Layout (once): problems/<topic>/topic.yaml + problems/<topic>/<slug>/ (grader.loader.layout_errors)

Per problem:
  schema    problem.yaml valid + file structure (grader.loader)
  csv       every data/<test>/<table>.csv header == declared columns, values parse as declared types
  guard     solution and wrong_solutions pass the SQL guard (sql only; needs sqlglot)
  solution  reference solution runs on every test and is AC (sql: needs psycopg + a PostgreSQL server)
  wrong     every wrong_solutions/* gets overall verdict WA

Exit code 0 when every problem passes, 1 otherwise (2 for usage errors).
--allow-missing-engines turns checks that need sqlglot/psycopg/PostgreSQL into SKIP instead of FAIL
(for machines without them; CI must not use it).

PostgreSQL: set GRADER_PG_DSN to a running server (e.g. `docker compose up -d postgres`), or have
PostgreSQL binaries installed (Linux/macOS, not root) for a throwaway cluster. See grader.sql.pg_server.
"""

from __future__ import annotations

import argparse
import importlib.util
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parents[1]
try:
    import grader  # noqa: F401
except ImportError:  # running from a checkout without `pip install -e packages/grader`
    sys.path.insert(0, str(REPO_ROOT / "packages" / "grader"))

from grader.io import CsvSchemaError, load_table  # noqa: E402
from grader.loader import (  # noqa: E402
    ProblemDir,
    ProblemLoadError,
    discover_problem_dirs,
    layout_errors,
    load_problem_dir,
)
from grader.local import SolutionError, compute_expected, grade_local  # noqa: E402
from grader.spec import ProblemType  # noqa: E402
from grader.verdict import Verdict, aggregate  # noqa: E402

OK, FAIL, SKIP, NA = "ok", "FAIL", "skip", "-"
CHECKS = ("schema", "csv", "guard", "solution", "wrong")


def engine_available(name: str) -> bool:
    return importlib.util.find_spec(name) is not None


@dataclass
class ProblemReport:
    name: str
    status: dict[str, str] = field(default_factory=lambda: dict.fromkeys(CHECKS, NA))
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    problem: ProblemDir | None = None

    @property
    def passed(self) -> bool:
        return FAIL not in self.status.values()

    def fail(self, check: str, message: str) -> None:
        self.status[check] = FAIL
        self.errors.append(f"[{check}] {message}")


def _missing_engines(problem: ProblemDir, *, need_runner: bool) -> list[str]:
    if problem.spec.type is ProblemType.EXCEL:
        if not need_runner:
            return []
        from grader.runners.excel import engine_available as excel_engine

        ok, reason = excel_engine()
        return [] if ok else [f"Excel engine ({reason})"]
    if problem.spec.type is not ProblemType.SQL:
        return []
    needed = ["sqlglot", "psycopg"] if need_runner else ["sqlglot"]
    missing = [n for n in needed if not engine_available(n)]
    if need_runner and not missing:
        from grader.sql.pg_server import server_unavailable_reason

        reason = server_unavailable_reason()
        if reason is not None:
            missing.append(f"PostgreSQL ({reason})")
    return missing


def _engine_gate(report: ProblemReport, check: str, missing: list[str], allow_missing: bool) -> bool:
    """Return True when the check can run; otherwise mark it SKIP or FAIL."""
    if not missing:
        return True
    if allow_missing:
        report.status[check] = SKIP
    else:
        report.fail(check, f"required engine(s) not available: {', '.join(missing)}")
    return False


def check_csv(report: ProblemReport, problem: ProblemDir) -> None:
    for test in problem.spec.tests:
        for table, columns in problem.spec.tables.items():
            try:
                load_table(problem.table_csv(test.id, table), columns)
            except CsvSchemaError as exc:
                report.fail("csv", str(exc))
    if report.status["csv"] == NA:
        report.status["csv"] = OK


def check_guard(report: ProblemReport, problem: ProblemDir, allow_missing: bool) -> None:
    if problem.spec.type is not ProblemType.SQL:
        return
    if not _engine_gate(report, "guard", _missing_engines(problem, need_runner=False), allow_missing):
        return
    from grader.runners import UserCompileError
    from grader.sql.guard import check_sql

    for path in (problem.solution_path, *problem.wrong_solution_paths):
        try:
            check_sql(path.read_text(encoding="utf-8"))
        except UserCompileError as exc:
            report.fail("guard", f"{path.relative_to(problem.root).as_posix()}: {exc.message}")
    if report.status["guard"] == NA:
        report.status["guard"] = OK


def check_solutions(report: ProblemReport, problem: ProblemDir, allow_missing: bool, verbose: bool) -> None:
    missing = _missing_engines(problem, need_runner=True)
    if not _engine_gate(report, "solution", missing, allow_missing):
        if allow_missing:
            report.status["wrong"] = SKIP
        return

    try:
        expected = compute_expected(problem)
    except (SolutionError, NotImplementedError, CsvSchemaError) as exc:
        report.fail("solution", str(exc))
        return
    for test_id, frame in expected.items():
        if len(frame) == 0:
            report.warnings.append(f"solution returns 0 rows on test {test_id!r}")
    if problem.spec.type is ProblemType.EXCEL:
        _check_excel_expected(report, problem, expected)

    results = grade_local(problem, problem.read_solution(), expected=expected)
    bad = [f"{r.test_id}={r.verdict.value} ({r.reason})" for r in results if r.verdict is not Verdict.AC]
    if bad:
        report.fail("solution", f"solution not AC: {', '.join(bad)}")
    elif report.status["solution"] != FAIL:
        report.status["solution"] = OK

    if not problem.wrong_solution_paths:
        report.warnings.append("no wrong_solutions/ (regression coverage missing)")
        return
    wa = 0
    trap_tests = {trap: t.id for t in problem.spec.tests for trap in t.traps}
    for path in problem.wrong_solution_paths:
        results = grade_local(problem, path.read_text(encoding="utf-8"), expected=expected)
        overall = aggregate(results).verdict
        focus_test = trap_tests.get(path.stem)
        if focus_test and any(r.test_id == focus_test and r.verdict is Verdict.AC for r in results):
            report.errors.append(f"[wrong] {path.name}: declared as a trap of test {focus_test!r} but passes it")
            report.status["wrong"] = FAIL
        per_test = ", ".join(f"{r.test_id}={r.verdict.value}" for r in results)
        if overall is Verdict.WA:
            wa += 1
            if verbose:
                report.warnings.append(f"{path.name}: WA ({per_test})")
        else:
            report.errors.append(f"[wrong] {path.name}: expected WA, got {overall.value} ({per_test})")
    total = len(problem.wrong_solution_paths)
    if report.status["wrong"] != FAIL:
        report.status["wrong"] = f"{wa}/{total}" if wa == total else FAIL


def _check_excel_expected(report: ProblemReport, problem: ProblemDir, expected: dict[str, Any]) -> None:
    """Excel: no error values in the expected answer, required functions exist in Univer and are
    used by the solution, and the hidden test's answer differs from every public one (anti hard-coding)."""
    from grader.compare import compare_frames
    from grader.excel.compare import missing_functions
    from grader.normalize import frame_rows

    for test_id, frame in expected.items():
        errors = {v for row in frame_rows(frame) for v in row if isinstance(v, str) and v.startswith("#")}
        if errors:
            report.fail("solution", f"solution gives Excel errors on test {test_id!r}: {sorted(errors)}")
    required = problem.spec.checker.required_functions
    unused = missing_functions(problem.read_solution(), required)
    if unused:
        report.fail("solution", f"solution does not use required functions {unused}")
    unsupported = _unsupported_functions(required)
    if unsupported:
        report.fail("solution", f"Univer does not support {unsupported}")
    public = [t.id for t in problem.spec.public_tests]
    for test in problem.spec.tests:
        if test.hidden and any(
            compare_frames(expected[test.id], expected[p], problem.spec.checker)[0].value == "AC" for p in public
        ):
            message = f"hidden test {test.id!r} gives the same answer as a public test (hard-coding passes)"
            report.fail("solution", message)


def _unsupported_functions(names: list[str]) -> list[str]:
    if not names:
        return []
    import json
    import os
    import subprocess

    from grader.runners.excel import engine_script

    script = engine_script().parent / "functions.mjs"
    try:
        out = subprocess.run(
            [os.environ.get("GRADER_NODE", "node"), str(script), *names], capture_output=True, check=True, timeout=30
        )
        return list(json.loads(out.stdout)["missing"])
    except (OSError, subprocess.SubprocessError, ValueError, KeyError):
        return []  # cannot tell: the solution run already proves the functions it uses work


def validate_problem(problem_dir: Path, *, allow_missing_engines: bool = False, verbose: bool = False) -> ProblemReport:
    """Run every check on one problem directory and return the report."""
    report = ProblemReport(name=f"{problem_dir.parent.name}/{problem_dir.name}")
    try:
        problem = load_problem_dir(problem_dir)
    except ProblemLoadError as exc:
        for message in exc.errors:
            report.fail("schema", message)
        return report
    report.problem = problem
    report.status["schema"] = OK
    check_csv(report, problem)
    if report.status["csv"] == FAIL:
        return report  # running code on malformed data only produces noise
    check_guard(report, problem, allow_missing_engines)
    check_solutions(report, problem, allow_missing_engines, verbose)
    return report


def print_table(reports: list[ProblemReport]) -> None:
    name_width = max([len("problem"), *(len(r.name) for r in reports)])
    header = f"{'problem':<{name_width}}  " + "  ".join(f"{c:<8}" for c in CHECKS) + "  result"
    print(header)
    print("-" * len(header))
    for r in reports:
        cells = "  ".join(f"{r.status[c]:<8}" for c in CHECKS)
        print(f"{r.name:<{name_width}}  {cells}  {'PASS' if r.passed else 'FAIL'}")
    print()
    for r in reports:
        for message in r.errors:
            print(f"ERROR {r.name}: {message}")
        for message in r.warnings:
            print(f"WARN  {r.name}: {message}")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate problem-as-code directories.")
    parser.add_argument("problems_dir", nargs="?", default=str(REPO_ROOT / "problems"), type=Path)
    parser.add_argument("--only", nargs="+", metavar="SLUG", help="validate only these problem folders")
    parser.add_argument(
        "--allow-missing-engines",
        action="store_true",
        help="SKIP (instead of FAIL) checks that need sqlglot/psycopg/PostgreSQL when they are not available",
    )
    parser.add_argument("-v", "--verbose", action="store_true", help="also list per-test verdicts of wrong solutions")
    args = parser.parse_args(argv)

    if not args.problems_dir.is_dir():
        print(f"not a directory: {args.problems_dir}", file=sys.stderr)
        return 2
    from grader.lessons import learning_errors

    layout = layout_errors(args.problems_dir) + learning_errors(args.problems_dir)
    for message in layout:
        print(f"ERROR layout: {message}")
    dirs = discover_problem_dirs(args.problems_dir)
    if args.only:
        wanted = set(args.only)
        unknown = wanted - {d.name for d in dirs}
        if unknown:
            print(f"unknown problem(s): {sorted(unknown)}", file=sys.stderr)
            return 2
        dirs = [d for d in dirs if d.name in wanted]
    if not dirs:
        print(f"no problems found in {args.problems_dir}", file=sys.stderr)
        return 2

    reports = [
        validate_problem(d, allow_missing_engines=args.allow_missing_engines, verbose=args.verbose) for d in dirs
    ]
    print_table(reports)
    failed = [r.name for r in reports if not r.passed]
    skipped = any(SKIP in r.status.values() for r in reports)
    print(
        f"\n{len(reports) - len(failed)}/{len(reports)} problems passed" + (" (some checks skipped)" if skipped else "")
    )
    if layout:
        print(f"layout: {len(layout)} error(s), see ERROR layout lines above")
    return 1 if failed or layout else 0


if __name__ == "__main__":
    raise SystemExit(main())
