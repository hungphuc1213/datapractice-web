# packages/grader/tests/test_runner_function.py
"""Function runner (python pyfunc mode, checker.function): argument kinds, result tables, checks."""

from __future__ import annotations

from pathlib import Path

import pytest

from grader.compare import compare_frames
from grader.normalize import frame_rows
from grader.runners import UserCompileError, UserRuntimeError
from grader.runners.function import constructs_used, run_function, to_frame
from grader.spec import CheckerConfig, FunctionSpec, ProblemSpec
from grader.verdict import Verdict

ORDERS = {"orders": {"sku": "TEXT", "qty": "INTEGER", "price": "NUMERIC", "day": "DATE"}}
RATE = {"rate": {"rate": "NUMERIC"}}


def _write(dir_: Path, name: str, text: str) -> None:
    (dir_ / f"{name}.csv").write_text(text, encoding="utf-8")


@pytest.fixture
def data(tmp_path: Path) -> Path:
    _write(tmp_path, "orders", "sku,qty,price,day\nA1,2,10.5,2026-03-01\nB2,,4,2026-03-02\nA1,1,10.5,2026-03-05\n")
    _write(tmp_path, "rate", "rate\n0.08\n")
    return tmp_path


def spec(**kw: object) -> FunctionSpec:
    base: dict[str, object] = {"entry": "f", "args": {"orders": "records"}}
    base.update(kw)
    return FunctionSpec.model_validate(base)


def rows(df: object) -> list[tuple[object, ...]]:
    return frame_rows(df)  # type: ignore[arg-type]


def test_records_and_scalar_arguments(data: Path) -> None:
    code = "def f(orders, rate):\n    return round(sum((o['qty'] or 0) * o['price'] for o in orders) * (1 + rate), 2)\n"
    out = run_function(code, {**ORDERS, **RATE}, data, spec(args={"orders": "records", "rate": "scalar"}))
    assert list(out.columns) == ["result"]
    assert rows(out) == [(34.02,)]


def test_types_dates_are_text_and_empty_is_none(data: Path) -> None:
    code = "def f(orders):\n    o = orders[1]\n    return [isinstance(o['day'], str), o['qty'] is None, isinstance(o['price'], float)]\n"
    assert rows(run_function(code, ORDERS, data, spec())) == [(True,), (True,), (True,)]


@pytest.mark.parametrize(
    ("kind", "code", "expected"),
    [
        ("list", "def f(x):\n    return x\n", [(0.08,)]),
        ("mapping", "def f(x):\n    return x\n", None),
        ("rows", "def f(x):\n    return len(x)\n", [(1,)]),
        ("array", "def f(x):\n    return float(x.sum())\n", [(0.08,)]),
    ],
)
def test_other_kinds(data: Path, kind: str, code: str, expected: list[tuple[object, ...]] | None) -> None:
    if kind == "mapping":
        _write(data, "stock", "sku,qty\nA1,3\nB2,0\n")
        out = run_function(code, {"stock": {"sku": "TEXT", "qty": "INTEGER"}}, data, spec(args={"stock": "mapping"}))
        assert list(out.columns) == ["key", "value"] and rows(out) == [("A1", 3), ("B2", 0)]
        return
    assert rows(run_function(code, RATE, data, spec(args={"rate": kind}))) == expected


def test_keyed_argument(data: Path) -> None:
    _write(data, "customers", "id,name,city\nC1,An,HN\nC2,Binh,HCM\n")
    code = "def f(c):\n    return c['C2']['city']\n"
    tables = {"customers": {"id": "TEXT", "name": "TEXT", "city": "TEXT"}}
    assert rows(run_function(code, tables, data, spec(args={"customers": "keyed"}))) == [("HCM",)]


def test_result_shapes() -> None:
    assert list(to_frame({"a": 1, "b": 2}).columns) == ["key", "value"]
    assert list(to_frame([{"sku": "A", "n": 1}, {"sku": "B", "n": 2, "x": 3}]).columns) == ["sku", "n", "x"]
    assert list(to_frame([(1, "a"), (2, "b")]).columns) == ["c1", "c2"]
    assert rows(to_frame((2, 15))) == [(2,), (15,)]
    assert rows(to_frame({"x": [1, 2], "y": [3]})) == [("x", 1), ("x", 2), ("y", 3)]
    assert rows(to_frame({3, 1, 2})) == [(1,), (2,), (3,)]
    assert rows(to_frame(None)) == [(None,)]
    assert list(to_frame({"k": {"a": 1, "b": 2}}).columns) == ["key", "a", "b"]


def test_text_vs_number_is_wrong_answer(data: Path) -> None:
    good = run_function("def f(orders):\n    return 155\n", ORDERS, data, spec())
    bad = run_function("def f(orders):\n    return '155'\n", ORDERS, data, spec())
    assert compare_frames(bad, good, CheckerConfig())[0] is Verdict.WA
    assert compare_frames(good, good, CheckerConfig())[0] is Verdict.AC


def test_missing_entry_and_print_instead_of_return(data: Path) -> None:
    with pytest.raises(UserRuntimeError, match="was not found"):
        run_function("def g(orders):\n    return 1\n", ORDERS, data, spec())
    out = run_function("def f(orders):\n    print(len(orders))\n", ORDERS, data, spec())
    assert rows(out) == [(None,)]  # print() returns nothing: compared as a wrong answer, not a crash


def test_catch_returns_exception_name(data: Path) -> None:
    code = "def f(orders):\n    raise ValueError('bad')\n"
    assert rows(run_function(code, ORDERS, data, spec(catch=["ValueError"]))) == [("raises ValueError",)]
    with pytest.raises(UserRuntimeError, match="ValueError"):
        run_function(code, ORDERS, data, spec())
    custom = "class Low(Exception):\n    pass\n\ndef f(orders):\n    raise Low()\n"
    assert rows(run_function(custom, ORDERS, data, spec(catch=["Exception"]))) == [("raises Exception",)]


def test_check_mutation(data: Path) -> None:
    code = "def f(orders):\n    orders.pop()\n    return len(orders)\n"
    with pytest.raises(UserRuntimeError, match="changed its input `orders`"):
        run_function(code, ORDERS, data, spec(check_mutation=True))
    assert rows(run_function(code, ORDERS, data, spec())) == [(2,)]


def test_required_and_forbidden_constructs(data: Path) -> None:
    loop = "def f(orders):\n    out = []\n    for o in orders:\n        out.append(o['sku'])\n    return out\n"
    comp = "def f(orders):\n    return [o['sku'] for o in orders]\n"
    s = spec(required_constructs=["comprehension"], forbidden_constructs=["for"])
    with pytest.raises(UserCompileError, match="requires a list/dict/set comprehension"):
        run_function(loop, ORDERS, data, s)
    assert rows(run_function(comp, ORDERS, data, s)) == [("A1",), ("B2",), ("A1",)]
    with pytest.raises(UserCompileError, match="does not allow importing pandas"):
        run_function("import pandas as pd\n" + comp, ORDERS, data, spec(forbidden_constructs=["import:pandas"]))


def test_constructs_used_nested_and_calls() -> None:
    import ast

    tree = ast.parse("for a in x:\n    for b in y:\n        sorted(b)\nz = s.strip()\n")
    used = constructs_used(tree)
    assert {"for", "nested_for", "call:sorted", "call:.strip"} <= used
    assert "nested_for" not in constructs_used(ast.parse("for a in x:\n    pass\nfor b in y:\n    pass\n"))


def test_harness_drives_a_class_and_generators_are_consumed(data: Path) -> None:
    code = "class Counter:\n    def __init__(self):\n        self.n = 0\n    def add(self, k):\n        self.n += k\n"
    harness = "def run(orders):\n    c = Counter()\n    for o in orders:\n        c.add(o['qty'] or 0)\n    return c.n\n"
    assert rows(run_function(code, ORDERS, data, spec(entry="run", harness=harness))) == [(3,)]
    gen = "def f(orders):\n    for o in orders:\n        yield o['sku']\n"
    assert rows(run_function(gen, ORDERS, data, spec())) == [("A1",), ("B2",), ("A1",)]


def test_unsupported_return_type(data: Path) -> None:
    with pytest.raises(UserRuntimeError, match="returned a function"):
        run_function("def f(orders):\n    return f\n", ORDERS, data, spec())


def test_problem_spec_validation() -> None:
    base = {
        "slug": "python-711-order-total",
        "title": "T",
        "type": "python",
        "difficulty": "easy",
        "tables": ORDERS,
        "tests": [{"id": "visible", "hidden": False}, {"id": "hidden_1", "hidden": True}],
    }
    ok = ProblemSpec.model_validate({**base, "checker": {"function": {"entry": "f", "args": {"orders": "records"}}}})
    assert ok.checker.function is not None
    with pytest.raises(ValueError, match="must name every table"):
        ProblemSpec.model_validate({**base, "checker": {"function": {"entry": "f", "args": {"x": "list"}}}})
    with pytest.raises(ValueError, match="only valid for python"):
        ProblemSpec.model_validate(
            {**base, "type": "sql", "dialect": "postgres", "slug": "sql-711-x",
             "checker": {"function": {"entry": "f", "args": {"orders": "records"}}}}
        )
    with pytest.raises(ValueError, match="invalid construct"):
        FunctionSpec.model_validate({"entry": "f", "args": {}, "required_constructs": ["Bad Name"]})


def test_layout_new_courses(tmp_path: Path) -> None:
    """pyb problems need checker.function; a kpi topic may be lesson-only (with a quiz)."""
    from grader.loader import layout_errors

    quiz = "slug: kpi-demo-quiz-1\ntitle: Q\nquestions:\n- prompt: p\n  options: [a, b]\n  answer: 0\n  explanation: e\n"
    kpi = tmp_path / "kpi-demo"
    (kpi / "quizzes").mkdir(parents=True)
    (kpi / "topic.yaml").write_text("slug: kpi-demo\ntitle: KPI\norder: 901\ncourse: kpi\n", encoding="utf-8")
    assert layout_errors(tmp_path) == ["kpi-demo/: a kpi topic without problems needs lesson.md and a quiz"]
    (kpi / "lesson.md").write_text("# L\n", encoding="utf-8")
    (kpi / "quizzes" / "kpi-demo-quiz-1.yaml").write_text(quiz, encoding="utf-8")
    assert layout_errors(tmp_path) == []

    pyb = tmp_path / "pyb-demo"
    prob = pyb / "python-711-demo"
    prob.mkdir(parents=True)
    (pyb / "topic.yaml").write_text("slug: pyb-demo\ntitle: P\norder: 701\ncourse: pyb\n", encoding="utf-8")
    (prob / "problem.yaml").write_text(
        "slug: python-711-demo\ntitle: D\ntype: python\ndifficulty: easy\ntables:\n  xs: {x: INTEGER}\n"
        "tests:\n- {id: visible, hidden: false}\n- {id: hidden_1, hidden: true}\n",
        encoding="utf-8",
    )
    assert any("need checker.function" in e for e in layout_errors(tmp_path))


def test_numeric_array_missing_cells_are_nan(tmp_path: Path) -> None:
    import numpy as np

    _write(tmp_path, "temps", 'temp\n4.5\n""\n7.0\n')  # a single-column empty cell must be quoted
    code = "import numpy as np\n\ndef f(t):\n    return [float(np.isnan(t).sum()), float(np.nanmean(t))]\n"
    tables = {"temps": {"temp": "NUMERIC"}}
    assert rows(run_function(code, tables, tmp_path, spec(args={"temps": "array"}))) == [(1.0,), (5.75,)]
    _write(tmp_path, "grid", "a,b\n1,2\n3,4\n")
    code2 = "def f(g):\n    return g.sum(axis=1).tolist()\n"
    out = run_function(code2, {"grid": {"a": "INTEGER", "b": "INTEGER"}}, tmp_path, spec(args={"grid": "matrix"}))
    assert rows(out) == [(3,), (7,)]
    assert isinstance(np.array([1]), np.ndarray)


def test_super_init_and_dataclass_allowed(tmp_path):
    """OOP exercises: super().__init__ is allowed and dataclasses work in the solution module."""
    code = (
        "from dataclasses import dataclass\n"
        "class A:\n    def __init__(self, x):\n        self.x = x\n"
        "class B(A):\n    def __init__(self, x):\n        super().__init__(x * 2)\n"
        "@dataclass(order=True)\nclass P:\n    v: int\n"
        "def f(xs):\n    return [B(x).x for x in sorted(P(x) for x in xs)[0:1] for x in [x.v]]\n"
    )
    (tmp_path / "xs.csv").write_text("x\n3\n1\n2\n")
    out = run_function(code, {"xs": {"x": "INTEGER"}}, tmp_path, {"entry": "f", "args": {"xs": "list"}})
    assert out.iloc[0, 0] == 2


def test_escape_dunders_still_blocked():
    import pytest as _pytest
    from grader.runners import UserCompileError
    from grader.runners.python import check_python_source

    for attr in ("__class__", "__globals__", "__subclasses__", "__dict__"):
        with _pytest.raises(UserCompileError):
            check_python_source(f"x = (1).{attr}")
