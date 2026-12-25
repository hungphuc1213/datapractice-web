# scripts/authoring/sql_authoring.py
"""Authoring helpers for generated SQL problems (KPI Metrics `sql-8TN`, Data Storytelling `sql-9TN`).

A problem is described once in Python; `write_problem` renders the same folder layout as the hand-made
SQL problems:

    problem.yaml, starter.sql, solution.sql, wrong_solutions/*.sql, statement(.vi).md (example output =
    the solution run on Test case 1), editorial(.vi).md, insight(.vi).md,
    data/{visible,sample_2,sample_3,hidden_1}/<table>.csv

Test case 1's seed is searched until every wrong solution returns a different result on it, and the
hidden test must differ from every public one. `check_problem` grades the folder with grader.local
(PostgreSQL, started automatically by grader.sql.pg_server).
"""

from __future__ import annotations

import os
import subprocess
import tempfile
import textwrap
from collections.abc import Callable
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import numpy as np

from pyfunc_authoring import _cell, _frames_differ

TESTS = ("visible", "sample_2", "sample_3", "hidden_1")
DIFF_VI = {"easy": "dễ", "medium": "trung bình", "hard": "khó"}

Rows = list[tuple[Any, ...]]
Col = tuple[str, str, str, str]  # name, SQL type, description EN, description VI


@dataclass
class W:
    name: str
    bug_en: str
    bug_vi: str
    sql: str


@dataclass
class S:
    num: str  # "842"
    tail: str
    title: str
    title_vi: str
    difficulty: str
    company_en: str  # context paragraph
    company_vi: str
    tables: dict[str, list[Col]]
    make: Callable[[np.random.Generator, str], dict[str, Rows]]
    req_en: list[str]
    req_vi: list[str]
    out: list[tuple[str, str, str]]  # column, description EN, description VI
    solution: str
    wrongs: list[W]
    approach_en: list[str]
    approach_vi: list[str]
    insight_en: str
    insight_vi: str
    tags: list[str] = field(default_factory=list)
    sort_en: str = ""  # empty -> order not required
    sort_vi: str = ""
    float_tolerance: float = 1e-6
    seed: int = 1

    @property
    def slug(self) -> str:
        return f"sql-{self.num}-{self.tail}"

    @property
    def order_matters(self) -> bool:
        return bool(self.sort_en)


def sql(body: str) -> str:
    return textwrap.dedent(body).strip() + "\n"


def _schema(p: S) -> dict[str, dict[str, str]]:
    return {t: {c[0]: c[1] for c in cols} for t, cols in p.tables.items()}


def write_tables(folder: Path, p: S, tables: dict[str, Rows]) -> None:
    folder.mkdir(parents=True, exist_ok=True)
    for t, cols in p.tables.items():
        lines = [",".join(c[0] for c in cols)]
        for row in tables[t]:
            if len(row) != len(cols):
                raise ValueError(f"{p.slug}/{t}: row {row} does not match columns")
            lines.append(",".join(_cell(v) for v in row))
        (folder / f"{t}.csv").write_text("\n".join(lines) + "\n", encoding="utf-8")


PSQL = os.environ.get("SQL_AUTHORING_PSQL")  # "<psql binary>|<host or socket dir>": author-side fallback without psycopg


def run_psql(src: str, schema: dict[str, dict[str, str]], data_dir: Path):  # noqa: ANN201 - pandas frame
    """Run one query with the psql CLI in a throw-away database (no guard / normalization: authoring checks only)."""
    import io
    import secrets

    import pandas as pd

    binary, host = PSQL.split("|")
    db = "a_" + secrets.token_hex(6)
    base = [binary, "-h", host, "-U", "postgres", "-v", "ON_ERROR_STOP=1", "-X", "-q"]
    subprocess.run(base + ["-d", "postgres", "-c", f"CREATE DATABASE {db}"], check=True, capture_output=True)
    try:
        script = []
        for t, cols in schema.items():
            script.append(f"CREATE TABLE {t} ({', '.join(f'{c} {ty}' for c, ty in cols.items())});")
            script.append(f"\\copy {t} FROM '{data_dir / (t + '.csv')}' WITH (FORMAT csv, HEADER true)")
        query = src.strip().rstrip(";")
        script.append(f"COPY ({query}) TO STDOUT WITH (FORMAT csv, HEADER true)")
        res = subprocess.run(base + ["-d", db, "-A"], input="\n".join(script), text=True, capture_output=True)
        if res.returncode != 0:
            raise RuntimeError(res.stderr.strip().splitlines()[-1] if res.stderr.strip() else "psql failed")
        frame = pd.read_csv(io.StringIO(res.stdout), dtype=str, keep_default_na=False, na_values=[""])
        for c in frame.columns:
            conv = pd.to_numeric(frame[c], errors="coerce")
            if conv.notna().sum() == frame[c].notna().sum():
                frame[c] = conv.astype(float).round(6)
        return frame
    finally:
        subprocess.run(base + ["-d", "postgres", "-c", f"DROP DATABASE {db} WITH (FORCE)"], capture_output=True)


def _run_dir(src: str, p: S, data_dir: Path):  # noqa: ANN201
    if PSQL:
        return run_psql(src, _schema(p), data_dir)
    from grader.runners.sql import run_sql

    return run_sql(src, _schema(p), data_dir)


def run(src: str, p: S, tables: dict[str, Rows]):  # noqa: ANN201 - pandas frame
    with tempfile.TemporaryDirectory() as tmp:
        os.chmod(tmp, 0o755)
        write_tables(Path(tmp), p, tables)
        frame = _run_dir(src, p, Path(tmp))
    if not p.order_matters:
        frame = frame.sort_values(list(frame.columns), na_position="first", kind="mergesort").reset_index(drop=True)
    return frame


def _safe(src: str, p: S, tables: dict[str, Rows]) -> Any:
    import pandas as pd

    try:
        return run(src, p, tables)
    except Exception:  # noqa: BLE001 - a crashing wrong solution differs anyway
        return pd.DataFrame({"__error__": [1]})


def make_data(p: S) -> dict[str, dict[str, Rows]]:
    data: dict[str, dict[str, Rows]] = {}
    for i, test in enumerate(TESTS):
        base = p.seed * 1000 + i * 100
        for attempt in range(60 if test in ("visible", "hidden_1") else 1):
            d = p.make(np.random.default_rng(base + attempt), test)
            if test == "visible":
                good = run(p.solution, p, d)
                if all(_frames_differ(good, _safe(w.sql, p, d)) for w in p.wrongs):
                    break
            elif test == "hidden_1":
                good = run(p.solution, p, d)
                if all(_frames_differ(good, run(p.solution, p, data[k])) for k in TESTS[:3]):
                    break
            else:
                break
        else:
            raise RuntimeError(f"{p.slug}: no {test} dataset satisfies the checks")
        data[test] = d
    return data


# ---------------------------------------------------------------- texts


def _yaml(p: S) -> str:
    import yaml

    doc: dict[str, Any] = {
        "slug": p.slug, "title": p.title, "title_vi": p.title_vi, "type": "sql", "difficulty": p.difficulty,
        "tags": p.tags, "dialect": "postgres", "timeout_s": 5, "tables": _schema(p),
        "checker": {"order_matters": p.order_matters, "check_column_names": True, "float_tolerance": p.float_tolerance,
                    "null_equals_zero": False, "required_functions": [], "target_cells": []},
        "tests": [{"id": t, "hidden": t == "hidden_1", "weight": 1} for t in TESTS],
    }
    return yaml.safe_dump(doc, allow_unicode=True, sort_keys=False, width=200)


def _md_cell(v: Any) -> str:
    import math

    if v is None or (isinstance(v, float) and math.isnan(v)) or type(v).__name__ in ("NAType", "NaTType"):
        return "NULL"
    if isinstance(v, bool) or type(v).__name__ in ("bool_", "bool"):
        return str(v).lower()  # as PostgreSQL and the result table write it
    if isinstance(v, float) and v.is_integer():
        return str(int(v))
    return str(v).replace("|", "\\|")


def _example(frame: Any, limit: int = 15) -> tuple[str, int, int]:
    cols = list(frame.columns)
    lines = ["| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
    for row in frame.head(limit).itertuples(index=False):
        lines.append("| " + " | ".join(_md_cell(v) for v in row) + " |")
    return "\n".join(lines), min(limit, len(frame)), len(frame)


def _statement(p: S, topic_title: str, course: str, example: Any, lang: str) -> str:
    en = lang == "en"
    diff = p.difficulty if en else DIFF_VI[p.difficulty]
    out = [f"# {p.title if en else p.title_vi}", "",
           (f"> Course: **{course}** · Topic: **{topic_title}** · Difficulty: **{diff}** · Dialect: **PostgreSQL**" if en else
            f"> Khóa: **{course}** · Chủ đề: **{topic_title}** · Độ khó: **{diff}** · Dialect: **PostgreSQL**"), "",
           "## Context" if en else "## Bối cảnh", "", p.company_en if en else p.company_vi, "",
           "## Data" if en else "## Dữ liệu", ""]
    for t, cols in p.tables.items():
        out += [f"**`{t}`**", "", "| Column | Type | Description |" if en else "| Cột | Kiểu | Mô tả |", "|---|---|---|"]
        out += [f"| `{c[0]}` | {c[1]} | {c[2] if en else c[3]} |" for c in cols]
        out.append("")
    out += ["## Requirements" if en else "## Yêu cầu", ""]
    out += [f"- {r}" for r in (p.req_en if en else p.req_vi)]
    out += ["", "## Output" if en else "## Kết quả", "",
            "Exact column names, in this order:" if en else "Đúng tên cột, theo thứ tự:", "",
            "| # | Column | Description |" if en else "| # | Cột | Mô tả |", "|---|---|---|"]
    out += [f"| {i} | `{c}` | {de if en else dv} |" for i, (c, de, dv) in enumerate(p.out, 1)]
    sort = (p.sort_en if en else p.sort_vi) or ("Not required (rows can be in any order)." if en else "Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).")
    table, shown, total = _example(example)
    out += ["", f"**{'Sorting' if en else 'Sắp xếp'}:** {sort}", "",
            (f"## Example output on the sample data ({shown}/{total} rows)" if en else f"## Kết quả mẫu trên dữ liệu ví dụ ({shown}/{total} dòng)"), "",
            table, "", "## Notes" if en else "## Lưu ý", ""]
    out += (["- Only `SELECT` / `WITH` statements are allowed (one statement).",
             "- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden "
             "check with new, private data; do not hardcode values."] if en else
            ["- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).",
             "- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn "
             "với dữ liệu mới, giữ kín; không chép cứng giá trị."])
    return "\n".join(out) + "\n"


def _editorial(p: S, lang: str) -> str:
    en = lang == "en"
    out = ["## Approach" if en else "## Hướng giải", ""]
    out += [f"{i}. {s}" for i, s in enumerate(p.approach_en if en else p.approach_vi, 1)]
    out += ["", "## Reference query" if en else "## Query tham khảo", "", "```sql", p.solution.rstrip(), "```", "",
            "## Common mistakes" if en else "## Lỗi thường gặp", ""]
    out += [f"- {w.bug_en if en else w.bug_vi}" for w in p.wrongs]
    out += ["", "## Try it yourself" if en else "## Tự làm lại", "",
            ("Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. "
             "Reading a solution is not the same as being able to write it.") if en else
            ("Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. "
             "Đọc lời giải không giống với tự viết được.")]
    return "\n".join(out) + "\n"


def write_problem(p: S, root: Path, topic: str, topic_titles: tuple[str, str], course_titles: tuple[str, str]) -> Path:
    folder = root / topic / p.slug
    (folder / "wrong_solutions").mkdir(parents=True, exist_ok=True)
    data = make_data(p)
    for test, tables in data.items():
        write_tables(folder / "data" / test, p, tables)
    (folder / "problem.yaml").write_text(_yaml(p), encoding="utf-8")
    (folder / "solution.sql").write_text(p.solution, encoding="utf-8")
    (folder / "starter.sql").write_text(
        f"-- Problem: {p.slug}\n-- Tables: {', '.join(p.tables)}\n-- Dialect: PostgreSQL. Only SELECT / WITH statements are allowed.\n"
        "-- Write your query below.\n\nSELECT\n", encoding="utf-8")
    for w in p.wrongs:
        (folder / "wrong_solutions" / f"{w.name}.sql").write_text(
            f"-- Expected verdict: WA\n-- Bug: {w.bug_en}\n-- Bug (vi): {w.bug_vi}\n" + w.sql, encoding="utf-8")
    example = _run_dir(p.solution, p, folder / "data" / "visible")
    for lang, title, course in (("en", topic_titles[0], course_titles[0]), ("vi", topic_titles[1], course_titles[1])):
        suffix = "" if lang == "en" else ".vi"
        (folder / f"statement{suffix}.md").write_text(_statement(p, title, course, example, lang), encoding="utf-8")
        (folder / f"editorial{suffix}.md").write_text(_editorial(p, lang), encoding="utf-8")
        (folder / f"insight{suffix}.md").write_text((p.insight_en if lang == "en" else p.insight_vi) + "\n", encoding="utf-8")
    return folder


def check_problem_psql(p: S, folder: Path) -> list[str]:
    """Author-side check without the grader's SQL stack: same rules, results compared after sorting."""
    errors: list[str] = []

    def out(src: str, test: str):  # noqa: ANN202
        f = run_psql(src, _schema(p), folder / "data" / test)
        if not p.order_matters:
            f = f.sort_values(list(f.columns), na_position="first", kind="mergesort").reset_index(drop=True)
        return f

    expected = {t: out(p.solution, t) for t in TESTS}
    if not all(_frames_differ(expected["hidden_1"], expected[k]) for k in TESTS[:3]):
        errors.append("hidden expected output equals a public one")
    for w in p.wrongs:
        try:
            if not any(_frames_differ(expected[t], out(w.sql, t)) for t in TESTS[:3]):
                errors.append(f"{w.name} passes every public test")
        except RuntimeError as exc:
            errors.append(f"{w.name} crashes: {exc}")
    return errors


def check_problem(folder: Path) -> list[str]:
    """Solution AC everywhere, wrong solutions WA (not CE/RE) and caught on a public test, hidden differs."""
    from grader.local import compute_expected, grade_local
    from grader.verdict import Verdict

    errors: list[str] = []
    expected = compute_expected(folder)
    public = [k for k in expected if k != "hidden_1"]
    if not all(_frames_differ(expected["hidden_1"], expected[k]) for k in public):
        errors.append("hidden expected output equals a public one")
    res = grade_local(folder, (folder / "solution.sql").read_text(encoding="utf-8"), expected=expected)
    if any(r.verdict is not Verdict.AC for r in res):
        errors.append("solution is not AC on every test: " + ", ".join(f"{r.test_id}={r.verdict.value}:{r.error}" for r in res))
    for wrong in sorted((folder / "wrong_solutions").glob("*.sql")):
        res = grade_local(folder, wrong.read_text(encoding="utf-8"), expected=expected)
        crashed = sorted({r.verdict.value for r in res if r.verdict not in (Verdict.AC, Verdict.WA)})
        if crashed:
            errors.append(f"{wrong.name} ends in {', '.join(crashed)} instead of WA: {[r.error for r in res][:1]}")
        elif all(r.verdict is Verdict.AC for r in res if not r.hidden):
            errors.append(f"{wrong.name} passes every public test")
    return errors
