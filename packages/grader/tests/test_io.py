# packages/grader/tests/test_io.py
from __future__ import annotations

import datetime as dt
from pathlib import Path

import pandas as pd
import pytest

from grader.io import (
    CsvSchemaError,
    load_table,
    load_table_raw,
    read_csv_header,
    read_csv_rows,
    write_expected_csv,
)
from grader.loader import load_problem_dir
from grader.normalize import frame_rows

from .conftest import problem_params

SCHEMA = {"id": "INTEGER", "name": "VARCHAR", "d": "DATE", "amount": "BIGINT", "rate": "DOUBLE", "ok": "BOOLEAN"}


def _write(tmp_path: Path, text: str, name: str = "t.csv", bom: bool = False) -> Path:
    path = tmp_path / name
    path.write_bytes((b"\xef\xbb\xbf" if bom else b"") + text.encode("utf-8"))
    return path


def test_load_typed_with_nulls(tmp_path: Path) -> None:
    path = _write(tmp_path, "id,name,d,amount,rate,ok\n1,An,2026-01-31,100,0.5,true\n2,,,,,\n", bom=True)
    df = load_table(path, SCHEMA)
    assert list(df.columns) == list(SCHEMA)
    assert str(df["id"].dtype) == "Int64"
    assert str(df["amount"].dtype) == "Int64"
    assert str(df["rate"].dtype) == "Float64"
    assert str(df["ok"].dtype) == "boolean"
    assert str(df["d"].dtype) == "datetime64[ns]"
    assert df["d"].iloc[0] == pd.Timestamp("2026-01-31")
    assert df["name"].iloc[0] == "An"
    # Row 2: every empty cell is NULL, including the VARCHAR one.
    assert frame_rows(df)[1] == (2, None, None, None, None, None)


def test_raw_load_keeps_strings(tmp_path: Path) -> None:
    path = _write(tmp_path, "id,name,d,amount,rate,ok\n1, An ,2026-01-31,100,0.5,1\n")
    df = load_table_raw(path, SCHEMA)
    assert df.iloc[0].tolist() == ["1", " An ", "2026-01-31", "100", "0.5", "1"]


def test_header_must_match_names_and_order(tmp_path: Path) -> None:
    path = _write(tmp_path, "name,id\nAn,1\n")
    with pytest.raises(CsvSchemaError, match="does not match declared columns"):
        read_csv_rows(path, {"id": "INTEGER", "name": "VARCHAR"})


def test_header_missing_column(tmp_path: Path) -> None:
    path = _write(tmp_path, "id\n1\n")
    with pytest.raises(CsvSchemaError, match="does not match"):
        read_csv_rows(path, {"id": "INTEGER", "name": "VARCHAR"})


@pytest.mark.parametrize(
    ("col_type", "value"),
    [
        ("INTEGER", "1.5"),
        ("INTEGER", "abc"),
        ("INTEGER", "3000000000"),  # out of INTEGER range
        ("DATE", "31/01/2026"),
        ("DOUBLE", "x"),
        ("BOOLEAN", "maybe"),
    ],
)
def test_bad_values_rejected_with_location(tmp_path: Path, col_type: str, value: str) -> None:
    path = _write(tmp_path, f"v\n{value}\n")
    with pytest.raises(CsvSchemaError, match=r"t\.csv:2: column 'v'"):
        read_csv_rows(path, {"v": col_type})


def test_ragged_row_rejected(tmp_path: Path) -> None:
    path = _write(tmp_path, "a,b\n1,2,3\n")
    with pytest.raises(CsvSchemaError, match="expected 2 fields"):
        read_csv_rows(path, {"a": "INTEGER", "b": "INTEGER"})


def test_empty_file_rejected(tmp_path: Path) -> None:
    with pytest.raises(CsvSchemaError, match="empty file"):
        read_csv_rows(_write(tmp_path, ""), {"a": "INTEGER"})


def test_quoted_commas_and_unicode(tmp_path: Path) -> None:
    path = _write(tmp_path, 'id,name\n1,"Cà Phê, Sương Sớm"\n')
    df = load_table(path, {"id": "INTEGER", "name": "VARCHAR"})
    assert df["name"].iloc[0] == "Cà Phê, Sương Sớm"


def test_read_header(tmp_path: Path) -> None:
    assert read_csv_header(_write(tmp_path, "a,b\n1,2\n", bom=True)) == ["a", "b"]


def test_write_expected_csv(tmp_path: Path) -> None:
    frame = pd.DataFrame(
        {"k": ["a", None], "v": pd.Series([1, None], dtype="Int64"), "f": [0.5, 2.0], "b": [True, None]}
    )
    out = tmp_path / "expected.csv"
    write_expected_csv(frame, out)
    assert out.read_text(encoding="utf-8") == "k,v,f,b\na,1,0.5,true\n,,2.0,\n"


@pytest.mark.parametrize("problem_dir", problem_params())
def test_repo_problem_csvs_match_declared_tables(problem_dir: Path) -> None:
    prob = load_problem_dir(problem_dir)
    for test in prob.spec.tests:
        for table, columns in prob.spec.tables.items():
            path = prob.table_csv(test.id, table)
            assert read_csv_header(path) == list(columns)
            load_table(path, columns)  # every value parses as its declared type


# ---------------------------------------------------------------- arrow (needs pyarrow)


def test_arrow_round_trip(tmp_path: Path) -> None:
    pytest.importorskip("pyarrow")
    from grader.io import read_result_arrow, write_result_arrow

    frame = pd.DataFrame(
        {
            "i": pd.Series([1, None, 2**40], dtype=object),
            "f": [0.25, None, 3.0],
            "s": ["a", None, " b "],
            "b": [True, False, None],
            "d": [dt.date(2026, 1, 1), None, dt.date(2026, 12, 31)],
            "n": [None, None, None],
        }
    )
    path = tmp_path / "result.arrow"
    write_result_arrow(frame, path)
    back = read_result_arrow(path)
    assert list(back.columns) == ["i", "f", "s", "b", "d", "n"]
    assert frame_rows(back) == [
        (1, 0.25, "a", True, "2026-01-01", None),
        (None, None, None, False, None, None),
        (2**40, 3.0, "b", None, "2026-12-31", None),
    ]


def test_arrow_round_trip_empty_and_duplicate_columns(tmp_path: Path) -> None:
    pytest.importorskip("pyarrow")
    from grader.io import read_result_arrow, write_result_arrow

    empty = pd.DataFrame({"a": [], "b": []})
    write_result_arrow(empty, tmp_path / "e.arrow")
    back = read_result_arrow(tmp_path / "e.arrow")
    assert list(back.columns) == ["a", "b"]
    assert len(back) == 0

    dup = pd.DataFrame([[1, 2]], columns=["x", "x"])
    write_result_arrow(dup, tmp_path / "d.arrow")
    assert list(read_result_arrow(tmp_path / "d.arrow").columns) == ["x", "x"]
