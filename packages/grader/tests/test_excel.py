# packages/grader/tests/test_excel.py
"""Excel problems: template format, answer parsing, required functions, runner contract.

The runner tests use a stub engine (tests/fixtures/fake_excel_engine.mjs) that only echoes the Answer
sheet, so they need Node but not the Excel engine. Tests marked `needs_engine` run the real
sandboxes/excel/run.mjs (Univer) and are skipped when it is not installed (npm install in
sandboxes/excel, or inside the excel sandbox / tools image).
"""

from __future__ import annotations

import json
import shutil
from pathlib import Path

import pandas as pd
import pytest

from grader.excel.compare import missing_functions, required_functions_explanation, used_functions
from grader.excel.template import (
    col_index,
    col_letters,
    parse_cell,
    parse_formulas,
    parse_range,
    parse_template,
    target_range,
    template_errors,
)
from grader.runners import OutputTooLargeError, UserCompileError
from grader.runners.excel import engine_available, frame_from_values, run_excel, to_sheet_value
from grader.spec import ProblemSpec

FAKE_ENGINE = Path(__file__).parent / "fixtures" / "fake_excel_engine.mjs"
TABLES = {"orders": {"order_id": "INTEGER", "order_date": "DATE", "category": "TEXT", "amount": "NUMERIC"}}
CSV = "order_id,order_date,category,amount\n1,2026-01-05,Books,120.5\n2,2026-01-06,Toys,80\n3,2026-01-07,Books,\n"
TEMPLATE = {
    "cells": {"A1": "category", "B1": "revenue", "A2": "Books", "A3": "Toys"},
    "editable": ["B2:B3"],
    "columns": {"B": {"format": "number", "decimals": 2}},
}
TARGET = ["A1:B3"]

needs_node = pytest.mark.skipif(shutil.which("node") is None, reason="node is not installed")
needs_engine = pytest.mark.skipif(not engine_available()[0], reason="the Excel engine engine not installed")


def _data_dir(tmp_path: Path) -> Path:
    d = tmp_path / "data"
    d.mkdir(exist_ok=True)
    (d / "orders.csv").write_text(CSV, encoding="utf-8")
    return d


# --- A1 references -------------------------------------------------------------------------------


@pytest.mark.parametrize(("letters", "index"), [("A", 0), ("Z", 25), ("AA", 26), ("AZ", 51), ("BA", 52)])
def test_column_letters_round_trip(letters: str, index: int) -> None:
    assert col_index(letters) == index
    assert col_letters(index) == letters


def test_parse_cell_and_range() -> None:
    assert parse_cell("b2") == (1, 1)
    assert parse_range("A1:C10") == (0, 0, 9, 2)
    assert parse_range("D4") == (3, 3, 3, 3)
    for bad in ("A0", "1A", "A1:", "orders!A1", "$A$1"):
        with pytest.raises(ValueError):
            parse_range(bad)
    with pytest.raises(ValueError):
        parse_range("B2:A1")


# --- template.json ---------------------------------------------------------------------------------


def test_template_ok_and_consistent_with_target() -> None:
    tpl = parse_template(json.dumps(TEMPLATE))
    assert tpl.answer_sheet == "Answer"
    assert tpl.is_editable((1, 1)) and not tpl.is_editable((1, 0))
    assert template_errors(tpl, TARGET) == []


@pytest.mark.parametrize(
    ("change", "message"),
    [
        ({"cells": {"A1": "=1+1"}, "editable": ["B2"]}, "constants"),
        ({"cells": {"B2": "x"}, "editable": ["B2:B3"]}, "both fixed and editable"),
        ({"editable": []}, "at least 1"),
        ({"editable": ["B2"], "extra": 1}, "Extra inputs"),
    ],
)
def test_template_rejects_bad_files(change: dict[str, object], message: str) -> None:
    with pytest.raises(ValueError, match=message):
        parse_template(json.dumps({**TEMPLATE, **change}))


def test_template_errors_header_and_editable() -> None:
    tpl = parse_template(json.dumps({"cells": {"A1": "category"}, "editable": ["D5"]}))
    errors = template_errors(tpl, TARGET)
    assert any("B1 must be a fixed text label" in e for e in errors)
    assert any("no editable cell inside the target" in e for e in errors)
    assert template_errors(tpl, ["A1:B3", "C1:C2"]) == [
        "excel problems declare exactly one checker.target_cells range (e.g. ['A1:B6'])"
    ]
    with pytest.raises(ValueError, match="header row"):
        target_range(["A1:B1"])


def test_problem_spec_excel_rules() -> None:
    base = {
        "slug": "excel-201-x",
        "title": "x",
        "type": "excel",
        "difficulty": "easy",
        "tables": TABLES,
        "tests": [{"id": "visible", "hidden": False}, {"id": "hidden_1", "hidden": True}],
    }
    ProblemSpec.model_validate({**base, "checker": {"target_cells": ["A1:B3"], "required_functions": ["SUMIFS"]}})
    with pytest.raises(ValueError, match="exactly one"):
        ProblemSpec.model_validate(base)
    with pytest.raises(ValueError, match="upper-case"):
        ProblemSpec.model_validate({**base, "checker": {"target_cells": ["A1:B3"], "required_functions": ["sumifs"]}})
    # Excel needs no hidden test (3 public datasets of the same layout already defeat typed numbers).
    three = [{"id": "visible", "hidden": False}, {"id": "sample_2", "hidden": False}, {"id": "sample_3", "hidden": False}]
    ProblemSpec.model_validate({**base, "tests": three, "checker": {"target_cells": TARGET}})
    with pytest.raises(ValueError, match="hidden"):
        ProblemSpec.model_validate({**base, "type": "python", "slug": "python-201-x", "tests": three})


# --- answers -------------------------------------------------------------------------------------


def test_parse_formulas_accepts_editable_cells_only() -> None:
    tpl = parse_template(json.dumps(TEMPLATE))
    got = parse_formulas(json.dumps({"B2": " =SUM(1,2) ", "b3": 5, "bug": "note"}), tpl)
    assert got == {(1, 1): "=SUM(1,2)", (2, 1): "5"}
    assert parse_formulas(json.dumps({"B2": "", "B3": None}), tpl) == {}
    assert parse_formulas("", tpl) == {}
    for bad, message in [
        ('{"A2": "=1"}', "not an answer cell"),
        ('{"XYZ": "=1"}', "not a cell reference"),
        ("[1]", "must be an object"),
        ("{oops", "not valid JSON"),
        ('{"B2": true}', "text, a number or a formula"),
        (json.dumps({"B2": "=" + "1+" * 600 + "1"}), "longer than"),
    ]:
        with pytest.raises(ValueError, match=message):
            parse_formulas(bad, tpl)
    with pytest.raises(ValueError, match="not a cell reference"):
        parse_formulas('{"bug": "x"}', tpl, allow_notes=False)


# --- required functions ----------------------------------------------------------------------------


def test_used_functions_ignores_strings_and_refs() -> None:
    assert used_functions('=SUMIFS(orders!D:D, orders!C:C, "IF(") + iferror(1, 0)') == {"SUMIFS", "IFERROR"}
    assert used_functions("=_xlfn.XLOOKUP(A2, x!A:A, x!B:B)") == {"XLOOKUP"}
    assert used_functions("='my sheet'!A1+LEN(B2)") == {"LEN"}
    assert used_functions("SUM(1)") == set()  # not a formula: typed text


def test_missing_functions_and_reason_has_no_data() -> None:
    code = json.dumps({"B2": "=SUMIF(orders!C:C, A2, orders!D:D)", "B3": "=COUNTIFS(orders!C:C, A3)"})
    assert missing_functions(code, ["SUMIF", "COUNTIFS"]) == []
    assert missing_functions(code, ["SUMIFS", "COUNTIFS", "averageifs"]) == ["SUMIFS", "AVERAGEIFS"]
    assert missing_functions("not json", ["SUM"]) == ["SUM"]
    reason = required_functions_explanation(["SUMIFS"])
    assert reason == {"code": "required_functions", "params": {"missing": ["SUMIFS"]}}


# --- engine output -> frame -------------------------------------------------------------------------


def test_to_sheet_value_dates_are_excel_serials() -> None:
    import datetime as dt
    from decimal import Decimal

    assert to_sheet_value(dt.date(1900, 3, 1)) == 61
    assert to_sheet_value(dt.date(2026, 1, 1)) == 46023
    assert to_sheet_value(dt.datetime(2026, 1, 1, 12, 0)) == 46023.5
    assert to_sheet_value(Decimal("1.25")) == 1.25
    assert to_sheet_value(None) is None


def test_frame_from_values_header_trailing_blanks_errors() -> None:
    values = [
        ["category", "revenue"],
        ["Books", 120.5],
        ["Toys", {"error": "#DIV/0!"}],
        ["Games", ""],
        [None, None],
        ["", None],
    ]
    df = frame_from_values(values)
    assert list(df.columns) == ["category", "revenue"]
    assert df.shape == (3, 2)
    assert df.iloc[1, 1] == "#DIV/0!"
    assert pd.isna(df.iloc[2, 1])
    ints = frame_from_values([["n"], [3.0], [4.0]])
    assert str(ints["n"].dtype) == "Int64"
    with pytest.raises(OutputTooLargeError):
        frame_from_values([["n"], [1], [2], [3]], max_rows=2)


# --- runner contract (stub engine) ----------------------------------------------------------------


@needs_node
def test_run_excel_sends_sheets_and_reads_target(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("GRADER_EXCEL_SCRIPT", str(FAKE_ENGINE))
    df = run_excel(json.dumps({"B2": "=SUM(1)", "B3": "7"}), TABLES, _data_dir(tmp_path), json.dumps(TEMPLATE), TARGET)
    # The stub echoes the Answer sheet: the formula text comes back as text, the constant as typed.
    assert list(df.columns) == ["category", "revenue"]
    assert df.values.tolist() == [["Books", "=SUM(1)"], ["Toys", "7"]]


@needs_node
def test_run_excel_payload_has_typed_data(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("GRADER_EXCEL_SCRIPT", str(FAKE_ENGINE))
    tpl = {"cells": {"A1": "first_date", "B1": "first_amount", "C1": "blank"}, "editable": ["D2"]}
    df = run_excel('{"D2": "probe"}', TABLES, _data_dir(tmp_path), json.dumps(tpl), ["A1:C2"])
    # The stub copies orders!B2, orders!D2 and orders!D4 into row 2 when D2 says "probe".
    assert df.values.tolist() == [[46027, 120.5, None]]


@needs_node
def test_run_excel_unparsable_formula_is_compile_error(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("GRADER_EXCEL_SCRIPT", str(FAKE_ENGINE))
    with pytest.raises(UserCompileError, match="Cell B3"):
        run_excel('{"B2": "=1", "B3": "=SUM((1)"}', TABLES, _data_dir(tmp_path), json.dumps(TEMPLATE), TARGET)
    with pytest.raises(UserCompileError, match="not an answer cell"):
        run_excel('{"A2": "=1"}', TABLES, _data_dir(tmp_path), json.dumps(TEMPLATE), TARGET)


# --- real the Excel engine -----------------------------------------------------------------------------


@needs_engine
def test_univer_evaluates_answer(tmp_path: Path) -> None:
    code = json.dumps(
        {"B2": "=SUMIFS(orders!D:D, orders!C:C, A2)", "B3": "=ROUND(AVERAGEIFS(orders!D:D, orders!C:C, A3), 2)"}
    )
    df = run_excel(code, TABLES, _data_dir(tmp_path), json.dumps(TEMPLATE), TARGET)
    assert df.values.tolist() == [["Books", 120.5], ["Toys", 80]]


@needs_engine
def test_univer_dates_errors_and_parse_errors(tmp_path: Path) -> None:
    tpl = {"cells": {"A1": "year", "B1": "ratio", "C1": "missing"}, "editable": ["A2:C2"]}
    code = json.dumps(
        {"A2": "=YEAR(MIN(orders!B:B))", "B2": "=1/0", "C2": '=XLOOKUP(99, orders!A:A, orders!C:C, "none")'}
    )
    df = run_excel(code, TABLES, _data_dir(tmp_path), json.dumps(tpl), ["A1:C2"])
    assert df.values.tolist() == [[2026, "#DIV/0!", "none"]]
    with pytest.raises(UserCompileError):
        run_excel('{"A2": "=SUM(1,"}', TABLES, _data_dir(tmp_path), json.dumps(tpl), ["A1:C2"])


# --- problem directory + in-process grading (stub engine) -------------------------------------------


def _excel_problem(tmp_path: Path, required: list[str], solution: dict[str, str]) -> Path:
    import yaml

    root = tmp_path / "excel-topic" / "excel-201-revenue-by-category"
    for test_id in ("visible", "hidden_1"):
        (root / "data" / test_id).mkdir(parents=True)
        (root / "data" / test_id / "orders.csv").write_text(CSV, encoding="utf-8")
    (root.parent / "topic.yaml").write_text(
        yaml.safe_dump({"slug": "excel-topic", "course": "excel", "title": "T", "order": 299}), encoding="utf-8"
    )
    spec = {
        "slug": root.name,
        "title": "Revenue by category",
        "type": "excel",
        "difficulty": "easy",
        "tables": TABLES,
        "checker": {"target_cells": TARGET, "required_functions": required},
        "tests": [{"id": "visible", "hidden": False}, {"id": "hidden_1", "hidden": True}],
    }
    (root / "problem.yaml").write_text(yaml.safe_dump(spec, sort_keys=False), encoding="utf-8")
    (root / "statement.md").write_text("# Revenue\n", encoding="utf-8")
    (root / "template.json").write_text(json.dumps(TEMPLATE), encoding="utf-8")
    (root / "solution_formulas.json").write_text(json.dumps(solution), encoding="utf-8")
    return root


def test_loader_checks_excel_files(tmp_path: Path) -> None:
    from grader.loader import ProblemLoadError, load_problem_dir

    root = _excel_problem(tmp_path, [], {"B2": "=1", "C9": "=2"})
    with pytest.raises(ProblemLoadError, match="C9 is not an answer cell"):
        load_problem_dir(root)


@needs_node
def test_grade_local_required_function_turns_ac_into_wa(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    from grader.local import grade_local
    from grader.verdict import Verdict

    monkeypatch.setenv("GRADER_EXCEL_SCRIPT", str(FAKE_ENGINE))
    root = _excel_problem(tmp_path, ["SUMIFS"], {"B2": "=SUMIFS(1)", "B3": "=SUMIFS(2)"})
    ok = grade_local(root, json.dumps({"B2": "=SUMIFS(1)", "B3": "=SUMIFS(2)"}))
    assert [r.verdict for r in ok] == [Verdict.AC, Verdict.AC]
    wrong = grade_local(root, json.dumps({"B2": "=SUMIFS(1)", "B3": "=SUMIFS(9)"}))
    assert wrong[0].verdict is Verdict.WA and wrong[0].explanation["code"] == "values"
    # Same values typed without the required function: still WA, with the dedicated reason.
    root2 = _excel_problem(tmp_path / "b", ["SUMIFS"], {"B2": "1", "B3": "2"})
    typed = grade_local(root2, json.dumps({"B2": "1", "B3": "2"}))
    assert typed[1].verdict is Verdict.WA
    assert typed[1].explanation == {"code": "required_functions", "params": {"missing": ["SUMIFS"]}}
    assert typed[1].output is None and typed[1].error is None  # hidden test: nothing leaks


def test_loader_checks_test_focus_and_traps(tmp_path: Path) -> None:
    import yaml

    from grader.loader import ProblemLoadError, load_problem_dir

    root = _excel_problem(tmp_path, [], {"B2": "=1", "B3": "=2"})
    (root / "statement.md").write_text("# T\n\n## Requirements\n\n- rule one\n- rule two\n", encoding="utf-8")
    spec = yaml.safe_load((root / "problem.yaml").read_text(encoding="utf-8"))
    spec["tests"][0].update(focus=3, traps=["nope"])
    (root / "problem.yaml").write_text(yaml.safe_dump(spec, sort_keys=False), encoding="utf-8")
    with pytest.raises(ProblemLoadError) as err:
        load_problem_dir(root)
    assert "focus 3" in str(err.value) and "trap 'nope'" in str(err.value)
