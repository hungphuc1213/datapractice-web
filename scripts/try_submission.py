"""Grade one SQL file against a problem locally, the way the platform will (no Docker).

Usage:
    python scripts/try_submission.py problems/subqueries-and-ctes/sql-011-top3-spenders-rank my_answer.sql
    python scripts/try_submission.py problems/subqueries-and-ctes/sql-011-top3-spenders-rank \
        problems/subqueries-and-ctes/sql-011-top3-spenders-rank/wrong_solutions/limit_3.sql

SQL runs on PostgreSQL: set GRADER_PG_DSN (e.g. docker compose up -d postgres) or install
PostgreSQL locally (Linux/macOS). See grader.sql.pg_server.

Prints the verdict of every test, the overall verdict and the score.
For the visible test it also prints the learner's output (first rows).
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from grader.local import grade_local
from grader.verdict import aggregate


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("problem_dir", type=Path)
    parser.add_argument("code_file", type=Path)
    parser.add_argument("--dialect", default=None, help="source dialect: postgres (default) or bigquery")
    args = parser.parse_args()

    code = args.code_file.read_text(encoding="utf-8")
    results = grade_local(args.problem_dir, code, source_dialect=args.dialect)

    for r in results:
        label = "hidden " if r.hidden else "visible"
        line = f"[{label}] {r.test_id:<10} {r.verdict.value:<4}"
        if r.runtime_ms is not None:
            line += f" {r.runtime_ms} ms"
        if r.reason:
            line += f"  ({r.reason})"
        print(line)
        if r.error:
            print(f"    error: {r.error}")
        if not r.hidden and r.output is not None:
            print(r.output.head(10).to_string(index=False))

    total = aggregate(results)
    print(f"\n=> Verdict: {total.verdict.value}   Score: {total.score:.0f}/100")
    return 0


if __name__ == "__main__":
    sys.exit(main())
