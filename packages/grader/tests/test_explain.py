# packages/grader/tests/test_explain.py
"""grader.explain: learner-facing reasons, shown even for hidden tests, must never carry data."""

from __future__ import annotations

import json

import pandas as pd

from grader.explain import explain
from grader.spec import CheckerConfig

CFG = CheckerConfig()
ORDERED = CheckerConfig(order_matters=True)


def _df(**cols: list) -> pd.DataFrame:
    return pd.DataFrame(cols)


EXPECTED = _df(city=["Hanoi", "Hue", "Da Nang"], revenue=[120.5, 0.0, 99.25])


def test_ok() -> None:
    assert explain(EXPECTED.iloc[::-1], EXPECTED, CFG) == {"code": "ok", "params": {}}


def test_column_count_and_names() -> None:
    r = explain(EXPECTED[["city"]], EXPECTED, CFG)
    assert r["code"] == "column_count"
    assert r["params"]["expected"] == 2 and r["params"]["got"] == 1
    assert r["params"]["missing"] == ["revenue"]
    r = explain(EXPECTED.rename(columns={"revenue": "total"}), EXPECTED, CFG)
    assert r == {"code": "column_names", "params": {"missing": ["revenue"], "extra": ["total"]}}
    assert explain(EXPECTED[["revenue", "city"]], EXPECTED, CFG)["code"] == "column_order"


def test_row_count_direction_only() -> None:
    assert explain(EXPECTED.head(2), EXPECTED, CFG) == {"code": "row_count", "params": {"direction": "fewer"}}
    more = pd.concat([EXPECTED, EXPECTED.head(1)])
    assert explain(more, EXPECTED, CFG) == {"code": "row_count", "params": {"direction": "more"}}


def test_values_names_the_column() -> None:
    wrong = EXPECTED.assign(revenue=[120.5, 0.0, 10.0])
    assert explain(wrong, EXPECTED, CFG) == {"code": "values", "params": {"columns": ["revenue"], "hint": ""}}


def test_null_vs_zero_hint() -> None:
    exp = _df(city=["A", "B"], orders=[3.0, None])
    act = _df(city=["A", "B"], orders=[3.0, 0.0])
    assert explain(act, exp, CFG)["params"] == {"columns": ["orders"], "hint": "null_vs_zero"}


def test_rounding_hint() -> None:
    exp = _df(city=["A", "B"], avg=[1.24, 2.61])
    act = _df(city=["A", "B"], avg=[1.0, 3.0])
    assert explain(act, exp, CFG)["params"]["hint"] == "rounding"


def test_row_order_and_row_mix() -> None:
    assert explain(EXPECTED.iloc[::-1], EXPECTED, ORDERED)["code"] == "row_order"
    mixed = EXPECTED.assign(revenue=[0.0, 120.5, 99.25])  # same values per column, wrong rows
    assert explain(mixed, EXPECTED, CFG)["code"] == "row_mix"


def test_never_contains_data() -> None:
    secret_exp = _df(name=["S3cretA", "S3cretB", "S3cretC"], amount=[123456.78, 987654.32, 555.5])
    cases = [
        secret_exp.head(1),
        secret_exp.assign(amount=[1.0, 2.0, 3.0]),
        secret_exp.assign(name=["x", "y", "z"]),
        secret_exp.iloc[::-1],
    ]
    for act in cases:
        for cfg in (CFG, ORDERED):
            text = json.dumps(explain(act, secret_exp, cfg))
            for leak in ("S3cret", "123456", "987654", "555", '"3"', '"1"'):
                assert leak not in text


def test_grade_local_fills_explanation_for_every_test(make_python_problem) -> None:  # type: ignore[no-untyped-def]
    from grader.local import compute_expected, grade_local
    from grader.loader import load_problem_dir

    prob = load_problem_dir(make_python_problem())
    expected = compute_expected(prob)
    wrong = prob.wrong_solution_paths[0].read_text(encoding="utf-8")
    results = grade_local(prob, wrong, expected=expected)
    assert results[0].explanation == {"code": "ok", "params": {}}
    assert results[1].hidden and results[1].explanation is not None
    assert results[1].explanation["code"] == "row_count"


def test_compute_test_checks_names_caught_wrong_solutions(make_python_problem) -> None:  # type: ignore[no-untyped-def]
    from grader.local import compute_test_checks

    checks = compute_test_checks(make_python_problem())
    assert [c["test_id"] for c in checks] == ["visible", "hidden_1"]
    assert checks[0]["hidden"] is False and checks[1]["hidden"] is True
    # the fixture's wrong solution passes the sample and fails the hidden test
    assert checks[0]["catches"] == []
    assert checks[1]["catches"] == ["keeps_null_region"]
