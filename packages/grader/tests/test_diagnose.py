# packages/grader/tests/test_diagnose.py
"""Wrong-answer diagnosis: known-mistake matching + visible-output heuristics."""

from __future__ import annotations

import pandas as pd

from grader.diagnose import HIDDEN_HINTS, bug_note, matches_output, visible_hints
from grader.spec import CheckerConfig

CFG = CheckerConfig()  # order_matters=False, check_column_names=True


def codes(actual: pd.DataFrame, expected: pd.DataFrame, cfg: CheckerConfig = CFG) -> list[str]:
    return [h.code for h in visible_hints(actual, expected, cfg)]


EXPECTED = pd.DataFrame({"city": ["A", "B", "C"], "total": [10, 0, 7]})


def test_bug_note_parsing() -> None:
    assert (
        bug_note("-- Expected verdict: WA\n-- Bug: uses COUNT(*) -> counts NULLs\nSELECT 1")
        == "Uses COUNT(*) → counts NULLs"
    )
    assert bug_note("SELECT 1") is None


def test_matches_known_mistake_output_regardless_of_order() -> None:
    mistake = pd.DataFrame({"city": ["C", "A"], "total": [7, 10]})
    learner = pd.DataFrame({"city": ["A", "C"], "total": [10, 7]})
    assert matches_output(learner, mistake, CFG)
    assert not matches_output(EXPECTED, mistake, CFG)


def test_column_problems() -> None:
    assert codes(pd.DataFrame({"city": ["A"]}), EXPECTED) == ["columns"]
    msg = visible_hints(pd.DataFrame({"city": ["A"], "sum": [1]}), EXPECTED, CFG)[0].message
    assert "`total`" in msg and "`sum`" in msg
    swapped = pd.DataFrame({"total": [10, 0, 7], "city": ["A", "B", "C"]})
    assert codes(swapped, EXPECTED) == ["column_order"]


def test_row_count_hints() -> None:
    assert codes(EXPECTED.iloc[:2], EXPECTED)[0] == "missing_rows"
    assert codes(EXPECTED.iloc[:0], EXPECTED) == ["no_rows"]
    dup = pd.concat([EXPECTED, EXPECTED.iloc[:1]], ignore_index=True)
    assert codes(dup, EXPECTED)[0] == "duplicates"
    extra = pd.concat([EXPECTED, pd.DataFrame({"city": ["D"], "total": [1]})], ignore_index=True)
    assert codes(extra, EXPECTED)[0] == "extra_rows"


def test_value_hints() -> None:
    null_zero = pd.DataFrame({"city": ["A", "B", "C"], "total": [10, None, 7]})
    assert codes(null_zero, EXPECTED) == ["column_null_zero"]
    pct_exp = pd.DataFrame({"k": [1, 2], "pct": [33.33, 66.67]})
    assert codes(pd.DataFrame({"k": [1, 2], "pct": [33, 66]}), pct_exp) == ["column_rounding"]
    names_exp = pd.DataFrame({"k": [1, 2], "name": ["Anna Le", "Bao Tran"]})
    assert codes(pd.DataFrame({"k": [1, 2], "name": [" anna le", "BAO TRAN"]}), names_exp) == ["column_text_format"]
    sign_exp = pd.DataFrame({"k": [1, 2], "variance": [50, -20]})
    assert codes(pd.DataFrame({"k": [1, 2], "variance": [-50, 20]}), sign_exp) == ["column_sign"]


def test_order_hint_only_when_order_matters() -> None:
    reordered = EXPECTED.iloc[::-1].reset_index(drop=True)
    assert codes(reordered, EXPECTED, CheckerConfig(order_matters=True)) == ["order"]


def test_hidden_hints_contain_no_data() -> None:
    assert all("{" not in h.message for h in HIDDEN_HINTS)
    assert HIDDEN_HINTS[0].code == "hidden_edge_cases"


# ---------------------------------------------------------------- languages (2026-11-17)


def test_python_problems_get_pandas_advice() -> None:
    import pandas as pd

    from grader.diagnose import hidden_hints, visible_hints
    from grader.spec import CheckerConfig

    cfg = CheckerConfig()
    exp = pd.DataFrame({"city": ["A", "B", "C"], "n": [1, 2, 3]})
    act = pd.DataFrame({"city": ["A", "B"], "n": [1, 2]})
    sql = visible_hints(act, exp, cfg, "sql")[0]
    py = visible_hints(act, exp, cfg, "python")[0]
    assert sql.code == py.code == "missing_rows"
    assert "LEFT JOIN" in sql.message and "merge(how='inner')" in py.message
    assert py.params == {"n_act": "2", "n_exp": "3"}  # the web re-renders the message from code + params
    assert all("COALESCE" not in h.message for h in hidden_hints("python"))


def test_column_hint_params() -> None:
    import pandas as pd

    from grader.diagnose import visible_hints
    from grader.spec import CheckerConfig

    exp = pd.DataFrame({"city": ["a"], "n": [1]})
    act = pd.DataFrame({"city": ["a"], "total": [1]})
    (h,) = visible_hints(act, exp, CheckerConfig(), "python")
    assert h.code == "columns" and h.params["missing"] == "n" and h.params["extra"] == "total"
    assert h.as_dict()["params"]["n_exp"] == "2"


def test_bug_notes_in_both_languages_and_python_comments() -> None:
    from grader.diagnose import bug_note, bug_note_vi

    sql = "-- Bug: uses INNER JOIN -> drops users\n-- Bug (vi): dùng INNER JOIN nên mất user\nSELECT 1"
    py = "# Bug: forgets fillna(0)\n# Bug (vi): quên fillna(0)\ndef solve(df):\n    return df"
    assert bug_note(sql) == "Uses INNER JOIN → drops users"
    assert bug_note_vi(sql) == "Dùng INNER JOIN nên mất user"
    assert bug_note(py) == "Forgets fillna(0)" and bug_note_vi(py) == "Quên fillna(0)"
    assert bug_note_vi("-- Bug: only english") is None
