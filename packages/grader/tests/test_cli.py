# packages/grader/tests/test_cli.py
"""`grader-run` contract (architecture §7): /job, /data in; /out/result.arrow + meta.json out."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from grader.cli import EXIT_INTERNAL_ERROR, EXIT_OK, main

from .conftest import require_postgres

TABLES = {"sales": {"sale_id": "INTEGER", "region": "VARCHAR", "sale_date": "DATE", "amount": "BIGINT"}}
CSV = "sale_id,region,sale_date,amount\n1,North,2026-01-01,100\n2,South,2026-01-02,250\n3,North,2026-01-03,50\n"


def _setup(tmp_path: Path, code: str | bytes, tables: object = TABLES) -> tuple[Path, Path, Path]:
    job, data, out = tmp_path / "job", tmp_path / "data", tmp_path / "out"
    for d in (job, data, out):
        d.mkdir(parents=True)
    (job / "code").write_bytes(code if isinstance(code, bytes) else code.encode("utf-8"))
    (job / "tables.json").write_text(json.dumps(tables), encoding="utf-8")
    (data / "sales.csv").write_text(CSV, encoding="utf-8")
    return job, data, out


def _run(kind: str, job: Path, data: Path, out: Path) -> int:
    return main(["--type", kind, "--job", str(job), "--data", str(data), "--out", str(out)])


def _meta(out: Path) -> dict[str, object]:
    return json.loads((out / "meta.json").read_text(encoding="utf-8"))


def test_python_compile_error_writes_meta_only(tmp_path: Path) -> None:
    job, data, out = _setup(tmp_path, "def solve(df) return df")
    assert _run("python", job, data, out) == EXIT_OK
    meta = _meta(out)
    assert meta["status"] == "ce"
    assert "SyntaxError" in str(meta["error"])
    assert isinstance(meta["runtime_ms"], int)
    assert not (out / "result.arrow").exists()


def test_python_runtime_error(tmp_path: Path) -> None:
    job, data, out = _setup(tmp_path, "def solve(df):\n    return df['nope']\n")
    assert _run("python", job, data, out) == EXIT_OK
    assert _meta(out)["status"] == "re"
    assert not (out / "result.arrow").exists()


def test_non_utf8_code_is_ce(tmp_path: Path) -> None:
    job, data, out = _setup(tmp_path, b"\xff\xfe\x00bad")
    assert _run("python", job, data, out) == EXIT_OK
    assert _meta(out)["status"] == "ce"


def test_invalid_tables_json_is_internal_error(tmp_path: Path) -> None:
    job, data, out = _setup(tmp_path, "def solve(df):\n    return df\n", tables={"sales": {"x": "GEOMETRY"}})
    assert _run("python", job, data, out) == EXIT_INTERNAL_ERROR
    assert not (out / "meta.json").exists()  # worker maps missing meta => SE


def test_bad_type_argument_rejected(tmp_path: Path) -> None:
    job, data, out = _setup(tmp_path, "x")
    with pytest.raises(SystemExit):
        _run("excel", job, data, out)


def test_python_ok_writes_result_arrow(tmp_path: Path) -> None:
    pytest.importorskip("pyarrow")
    from grader.io import read_result_arrow
    from grader.normalize import frame_rows

    code = "def solve(df):\n    return df.groupby('region', as_index=False)['amount'].sum()\n"
    job, data, out = _setup(tmp_path, code)
    assert _run("python", job, data, out) == EXIT_OK
    assert _meta(out) == {"status": "ok", "error": None, "runtime_ms": _meta(out)["runtime_ms"]}
    assert sorted(frame_rows(read_result_arrow(out / "result.arrow"))) == [("North", 150), ("South", 250)]


def test_sql_ok_and_ce(tmp_path: Path) -> None:
    pytest.importorskip("sqlglot")
    require_postgres()
    pytest.importorskip("pyarrow")
    from grader.io import read_result_arrow
    from grader.normalize import frame_rows

    job, data, out = _setup(tmp_path, "SELECT region, SUM(amount) AS total FROM sales GROUP BY region ORDER BY 1")
    assert _run("sql", job, data, out) == EXIT_OK
    assert _meta(out)["status"] == "ok"
    assert frame_rows(read_result_arrow(out / "result.arrow")) == [("North", 150), ("South", 250)]

    job2, data2, out2 = _setup(tmp_path / "ce", "DROP TABLE sales")
    assert _run("sql", job2, data2, out2) == EXIT_OK
    assert _meta(out2)["status"] == "ce"
    assert not (out2 / "result.arrow").exists()


def test_sql_timeout_reports_tle(tmp_path: Path) -> None:
    pytest.importorskip("sqlglot")
    require_postgres()
    # CPU-bound cross join of the 3-row table (3^20 rows), no temp files: statement_timeout fires.
    code = "SELECT COUNT(*) FROM " + ", ".join(f"sales s{i}" for i in range(20))
    job, data, out = _setup(tmp_path, code)
    args = ["--type", "sql", "--job", str(job), "--data", str(data), "--out", str(out), "--timeout", "0.5"]
    assert main(args) == EXIT_OK
    meta = _meta(out)
    assert meta["status"] == "tle"
    assert not (out / "result.arrow").exists()
