# scripts/authoring/pyfunc_authoring.py
"""Authoring helpers for function problems (python + checker.function), used by the Python for Beginner
and Python for Intermediate courses (problems/pyb-*/python-7kn-*, problems/pyi-*/python-8kn-*).

A problem is described once in Python; `write_problem` renders the folder:

    problem.yaml (checker.function), starter.py, solution.py, wrong_solutions/*.py,
    statement.md / statement.vi.md (example call computed from the solution on Test case 1),
    editorial.md / editorial.vi.md, data/{visible,sample_2,sample_3,hidden_1}/<arg>.csv

Every argument of the function is one input table (grader/runners/function.py converts it to a list of
dicts, a list, a single value, a dict...). Test case 1's seed is searched until every wrong solution fails
on it (so the diagnosis can name the mistake); `check_problem` grades everything with grader.local.

Exercise kinds (course plan): W write the function, F fill in the blanks (starter has ___),
B fix the bug (starter = buggy code), R refactor (required/forbidden constructs), C mini case.
"""

from __future__ import annotations

import pprint
import tempfile
import textwrap
from collections.abc import Callable, Sequence
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import numpy as np

TESTS = ("visible", "sample_2", "sample_3", "hidden_1")
DIFF_VI = {"easy": "dễ", "medium": "trung bình", "hard": "khó"}
KIND_EN = {
    "records": "a list of dicts, one per row",
    "list": "a list of values",
    "scalar": "a single value",
    "mapping": "a dict {{{k}: {v}}}",
    "keyed": "a dict {{{k}: {{other columns}}}}",
    "rows": "a list of rows (each a list)",
    "array": "a NumPy array",
    "matrix": "a 2-D NumPy array",
}
KIND_VI = {
    "records": "list các dict, mỗi dòng một dict",
    "list": "list các giá trị",
    "scalar": "một giá trị",
    "mapping": "dict {{{k}: {v}}}",
    "keyed": "dict {{{k}: {{các cột còn lại}}}}",
    "rows": "list các dòng (mỗi dòng là một list)",
    "array": "mảng NumPy",
    "matrix": "mảng NumPy 2 chiều",
}
PY_TYPE = {"INTEGER": "int", "BIGINT": "int", "NUMERIC": "float", "TEXT": "str", "DATE": "str (YYYY-MM-DD)",
           "TIMESTAMP": "str (YYYY-MM-DD HH:MM:SS)", "BOOLEAN": "bool"}
KIND_LABEL = {"W": ("Write the function", "Viết hàm"), "F": ("Fill in the blanks", "Điền vào chỗ trống"),
              "B": ("Fix the bug", "Sửa lỗi"), "R": ("Refactor", "Viết lại cho gọn"), "C": ("Mini case", "Case tổng hợp")}

STD_NOTES_EN = [
    "**Return** the result; printing it is not enough (a function without `return` gives `None`).",
    "Your function is graded on Test cases 1-3 (public data, shown with the expected result after you "
    "submit) and on a hidden check with new, private data: do not hardcode values from the example.",
]
STD_NOTES_VI = [
    "Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).",
    "Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một "
    "bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.",
]

Rows = list[tuple[Any, ...]]
Maker = Callable[[np.random.Generator, str], dict[str, Rows]]


@dataclass
class Arg:
    name: str
    kind: str  # records | list | scalar | mapping | keyed | rows | array | matrix
    cols: list[tuple[str, str, str, str]]  # (column, SQL type, description EN, description VI)


@dataclass
class Wrong:
    name: str
    bug_en: str
    bug_vi: str
    code: str


@dataclass
class P:
    num: str  # e.g. "711"
    tail: str  # kebab slug after the number
    title: str
    title_vi: str
    difficulty: str
    kind: str  # W F B R C
    entry: str
    args: list[Arg]
    make: Maker
    task_en: str
    task_vi: str
    req_en: list[str]
    req_vi: list[str]
    returns_en: str
    returns_vi: str
    solution: str
    wrongs: list[Wrong]
    approach_en: list[str]
    approach_vi: list[str]
    tags: list[str] = field(default_factory=list)
    starter: str | None = None  # F / B / R: explicit starter code
    order_matters: bool = True
    tol: float = 1e-6
    catch: list[str] = field(default_factory=list)
    check_mutation: bool = False
    required: list[str] = field(default_factory=list)
    forbidden: list[str] = field(default_factory=list)
    harness: str = ""
    notes_en: list[str] = field(default_factory=list)
    notes_vi: list[str] = field(default_factory=list)
    seed: int = 1
    timeout_s: int = 5
    prefix: str = "python"
    signature: str = ""  # harness problems: the code the learner writes (e.g. "def book(seat, booked=None):")

    @property
    def slug(self) -> str:
        return f"{self.prefix}-{self.num}-{self.tail}"

    @property
    def params(self) -> str:
        return ", ".join(a.name for a in self.args)


def code(body: str) -> str:
    return textwrap.dedent(body).strip("\n") + "\n"


# ---------------------------------------------------------------- data files


def _cell(v: Any) -> str:
    if v is None:
        return ""
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, float):
        return repr(round(v, 6))
    text = str(v)
    if any(ch in text for ch in ',"\n') or text != text.strip():
        return '"' + text.replace('"', '""') + '"'
    return text


def write_tables(folder: Path, p: P, tables: dict[str, Rows]) -> None:
    folder.mkdir(parents=True, exist_ok=True)
    for a in p.args:
        lines = [",".join(c[0] for c in a.cols)]
        for row in tables[a.name]:
            if len(row) != len(a.cols):
                raise ValueError(f"{p.slug}/{a.name}: row {row} does not match columns")
            line = ",".join(_cell(v) for v in row)
            lines.append(line if line else '""')  # a blank line would be skipped: quote the empty cell
        (folder / f"{a.name}.csv").write_text("\n".join(lines) + "\n", encoding="utf-8")


def _schema(p: P) -> dict[str, dict[str, str]]:
    return {a.name: {c[0]: c[1] for c in a.cols} for a in p.args}


def _function_spec(p: P) -> dict[str, Any]:
    spec: dict[str, Any] = {"entry": p.entry, "args": {a.name: a.kind for a in p.args}}
    if p.catch:
        spec["catch"] = p.catch
    if p.check_mutation:
        spec["check_mutation"] = True
    if p.required:
        spec["required_constructs"] = p.required
    if p.forbidden:
        spec["forbidden_constructs"] = p.forbidden
    if p.harness:
        spec["harness"] = p.harness
    return spec


def run_table(src: str, p: P, tables: dict[str, Rows]):  # noqa: ANN201 - pandas frame
    """Run code through the real runner (same conversion as the sandbox)."""
    from grader.runners.function import run_function

    with tempfile.TemporaryDirectory() as tmp:
        write_tables(Path(tmp), p, tables)
        return run_function(src, _schema(p), Path(tmp), _function_spec(p), timeout_s=p.timeout_s)


def call_native(src: str, p: P, tables: dict[str, Rows]) -> tuple[list[Any], Any]:
    """(arguments, raw return value) of the solution on a dataset, for the statement example."""
    from grader.runners.function import load_arguments
    from grader.spec import FunctionSpec

    with tempfile.TemporaryDirectory() as tmp:
        write_tables(Path(tmp), p, tables)
        args = load_arguments(Path(tmp), _schema(p), FunctionSpec.model_validate(_function_spec(p)))
    ns: dict[str, Any] = {}
    exec(compile(src, "solution.py", "exec"), ns)
    if p.harness:
        exec(compile(p.harness, "harness.py", "exec"), ns)
    import copy

    result = ns[p.entry](*copy.deepcopy(args))
    if hasattr(result, "__next__"):
        result = list(result)
    return args, result


def _frames_differ(a: Any, b: Any) -> bool:
    from grader.compare import compare_frames
    from grader.spec import CheckerConfig
    from grader.verdict import Verdict

    cfg = CheckerConfig(order_matters=True, float_tolerance=1e-6)
    return compare_frames(a, b, cfg)[0] is not Verdict.AC


def _safe(src: str, p: P, tables: dict[str, Rows]) -> Any:
    import pandas as pd

    try:
        return run_table(src, p, tables)
    except Exception:  # noqa: BLE001 - a crashing wrong solution differs anyway
        return pd.DataFrame({"__error__": [1]})


def make_data(p: P) -> dict[str, dict[str, Rows]]:
    data: dict[str, dict[str, Rows]] = {}
    for i, test in enumerate(TESTS):
        base = p.seed * 1000 + i * 100
        for attempt in range(300 if test == "visible" else 1):
            d = p.make(np.random.default_rng(base + attempt), test)
            if test != "visible" or not p.wrongs:
                break
            good = run_table(p.solution, p, d)
            if all(_frames_differ(good, _safe(w.code, p, d)) for w in p.wrongs):
                break
        else:
            raise RuntimeError(f"{p.slug}: no visible dataset catches every wrong solution")
        data[test] = d
    return data


# ---------------------------------------------------------------- texts


def _yaml_str(s: str) -> str:
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def _yaml(p: P) -> str:
    import yaml

    doc: dict[str, Any] = {
        "slug": p.slug,
        "title": p.title,
        "title_vi": p.title_vi,
        "type": "python",
        "difficulty": p.difficulty,
        "tags": p.tags,
        "timeout_s": p.timeout_s,
        "tables": _schema(p),
        "checker": {
            "order_matters": p.order_matters,
            "check_column_names": True,
            "float_tolerance": p.tol,
            "null_equals_zero": False,
            "function": _function_spec(p),
        },
        "tests": [
            {"id": "visible", "hidden": False, "weight": 1},
            {"id": "sample_2", "hidden": False, "weight": 1},
            {"id": "sample_3", "hidden": False, "weight": 1},
            {"id": "hidden_1", "hidden": True, "weight": 1},
        ],
    }
    return yaml.safe_dump(doc, allow_unicode=True, sort_keys=False, width=110)


def _short(value: Any, limit: int = 4) -> tuple[Any, int]:
    """First `limit` items of a long list/dict for display, and the full length (0 = not shortened)."""
    if isinstance(value, list) and len(value) > limit + 1:
        return value[:limit], len(value)
    if isinstance(value, dict) and len(value) > limit + 1:
        return dict(list(value.items())[:limit]), len(value)
    if isinstance(value, np.ndarray) and value.size > 12:
        return value, 0
    return value, 0


def _fmt(value: Any) -> str:
    if isinstance(value, np.ndarray):
        return "np." + repr(value)
    return pprint.pformat(value, width=96, sort_dicts=False)


def _example(p: P, args: Sequence[Any], result: Any, en: bool) -> str:
    lines = []
    for a, v in zip(p.args, args, strict=True):
        shown, total = _short(v)
        text = _fmt(shown)
        if total:
            more = f"  # first {len(shown)} of {total}" if en else f"  # {len(shown)} trên tổng {total}"
            text = text[:-1] + ", ...]" + more if text.endswith("]") else text[:-1] + ", ...}" + more
        lines.append(f"{a.name} = {text}")
    lines.append("")
    lines.append(f">>> {p.entry}({p.params})")
    shown, total = _short(result, 8)
    text = _fmt(shown)
    if total:
        text = text[:-1] + (", ...]" if text.endswith("]") else ", ...}")
        text += f"  # {total} items" if en else f"  # {total} phần tử"
    lines.append(text)
    return "\n".join(lines)


def _statement(p: P, topic_title: str, args: Sequence[Any], result: Any, lang: str) -> str:
    en = lang == "en"
    title = p.title if en else p.title_vi
    label = KIND_LABEL[p.kind][0 if en else 1]
    meta = (
        f"> Topic: **{topic_title}** · Difficulty: **{p.difficulty}** · Exercise: **{label}** · Language: **Python**"
        if en
        else f"> Chủ đề: **{topic_title}** · Độ khó: **{DIFF_VI[p.difficulty]}** · Dạng bài: **{label}** · Ngôn ngữ: **Python**"
    )
    h = (
        ["Task", "Function", "Arguments", "Requirements", "Return", "Example (Test case 1)", "Notes"]
        if en
        else ["Đề bài", "Hàm cần viết", "Đối số", "Yêu cầu", "Giá trị trả về", "Ví dụ (Test case 1)", "Ghi chú"]
    )
    out = [f"# {title}", "", meta, "", f"## {h[0]}", "", p.task_en if en else p.task_vi, ""]
    if p.kind == "F":
        out += ["The starter code has blanks `___`: replace each one so the function works." if en
                else "Code mẫu có các chỗ trống `___`: thay từng chỗ để hàm chạy đúng.", ""]
    if p.kind == "B":
        out += ["The starter code runs but gives wrong results. Find the bug and fix it." if en
                else "Code mẫu chạy được nhưng cho kết quả sai. Hãy tìm lỗi và sửa.", ""]
    sig = p.signature or f"def {p.entry}({p.params}):\n    ..."
    out += [f"## {h[1]}", "", "```python", sig, "```", ""]
    if p.harness:
        out += [("The grader runs your code through a small driver `" + p.entry + "(" + p.params + ")` on the data below "
                 "and compares what it collects.") if en else
                ("Bài chấm chạy code của bạn qua một hàm điều khiển `" + p.entry + "(" + p.params + ")` trên dữ liệu bên dưới "
                 "và so sánh kết quả thu được."), ""]
    out += [f"## {h[2]}", ""]
    for a in p.args:
        k = a.cols[0][0]
        v = a.cols[1][0] if len(a.cols) > 1 else ""
        kind = (KIND_EN if en else KIND_VI)[a.kind].format(k=k, v=v)
        out.append(f"- **`{a.name}`**: {kind}" + (":" if a.kind in ("records", "keyed", "rows", "matrix") or len(a.cols) > 1 else "."))
        if a.kind in ("records", "keyed", "rows", "matrix", "mapping") or len(a.cols) > 1:
            for c in a.cols:
                out.append(f"    - `{c[0]}` ({PY_TYPE[c[1].split('(')[0]]}): {c[2] if en else c[3]}")
        else:
            c = a.cols[0]
            out[-1] = out[-1][:-1] + f" ({PY_TYPE[c[1].split('(')[0]]}): {c[2] if en else c[3]}"
    out += ["", f"## {h[3]}", ""]
    out += [f"- {r}" for r in (p.req_en if en else p.req_vi)]
    out += ["", f"## {h[4]}", "", p.returns_en if en else p.returns_vi, ""]
    if not p.order_matters:
        out += ["The order of the items is not checked." if en else "Thứ tự các phần tử không được chấm.", ""]
    out += [f"## {h[5]}", "", "```python", _example(p, args, result, en), "```", "", f"## {h[6]}", ""]
    out += [f"- {x}" for x in ((p.notes_en + STD_NOTES_EN) if en else (p.notes_vi + STD_NOTES_VI))]
    return "\n".join(out) + "\n"


def _editorial(p: P, lang: str) -> str:
    en = lang == "en"
    out = ["## Approach" if en else "## Hướng làm", ""]
    out += [f"{i}. {s}" for i, s in enumerate(p.approach_en if en else p.approach_vi, 1)]
    out += ["", "## Reference solution" if en else "## Lời giải mẫu", "", "```python", p.solution.rstrip(), "```", ""]
    if p.wrongs:
        out += ["## Common mistakes" if en else "## Lỗi thường gặp", ""]
        out += [f"- {w.bug_en if en else w.bug_vi}" for w in p.wrongs]
        out.append("")
    out += [
        "## Try it yourself" if en else "## Tự làm lại",
        "",
        f"Close this tab, rewrite `{p.entry}` from memory, **Run** it on the sample data and **Submit**."
        if en
        else f"Đóng tab này, tự viết lại hàm `{p.entry}` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.",
    ]
    return "\n".join(out) + "\n"


def _starter(p: P) -> str:
    if p.starter is not None:
        return p.starter
    return f"def {p.entry}({p.params}):\n    # Write your code here\n    return None\n"


def write_problem(p: P, root: Path, topic: str, topic_titles: tuple[str, str]) -> Path:
    folder = root / topic / p.slug
    (folder / "wrong_solutions").mkdir(parents=True, exist_ok=True)
    data = make_data(p)
    for test, tables in data.items():
        write_tables(folder / "data" / test, p, tables)
    (folder / "problem.yaml").write_text(_yaml(p), encoding="utf-8")
    (folder / "solution.py").write_text(p.solution, encoding="utf-8")
    (folder / "starter.py").write_text(_starter(p), encoding="utf-8")
    for w in p.wrongs:
        (folder / "wrong_solutions" / f"{w.name}.py").write_text(
            f"# Expected verdict: WA\n# Bug: {w.bug_en}\n# Bug (vi): {w.bug_vi}\n" + w.code, encoding="utf-8"
        )
    args, result = call_native(p.solution, p, data["visible"])
    (folder / "statement.md").write_text(_statement(p, topic_titles[0], args, result, "en"), encoding="utf-8")
    (folder / "statement.vi.md").write_text(_statement(p, topic_titles[1], args, result, "vi"), encoding="utf-8")
    (folder / "editorial.md").write_text(_editorial(p, "en"), encoding="utf-8")
    (folder / "editorial.vi.md").write_text(_editorial(p, "vi"), encoding="utf-8")
    return folder


def check_problem(folder: Path, starter_must_fail: bool = True) -> list[str]:
    """Grade the folder with grader.local: solution AC everywhere, wrong solutions WA (not a crash) on a
    public test, hidden expected differs from the public ones, the starter does not already pass."""
    from grader.local import compute_expected, grade_local
    from grader.verdict import Verdict

    errors: list[str] = []
    expected = compute_expected(folder)
    public = [k for k in expected if k != "hidden_1"]
    if not all(_frames_differ(expected["hidden_1"], expected[k]) for k in public):
        errors.append("hidden expected output equals a public one")
    solution = (folder / "solution.py").read_text(encoding="utf-8")
    res = grade_local(folder, solution, expected=expected)
    if any(r.verdict is not Verdict.AC for r in res):
        errors.append("solution is not AC on every test: " + ", ".join(f"{r.test_id}={r.verdict.value}:{r.error}" for r in res))
    for wrong in sorted((folder / "wrong_solutions").glob("*.py")):
        res = grade_local(folder, wrong.read_text(encoding="utf-8"), expected=expected)
        crashed = sorted({r.verdict.value for r in res if r.verdict not in (Verdict.AC, Verdict.WA)})
        if crashed:
            errors.append(f"{wrong.name} ends in {', '.join(crashed)} instead of WA: {[r.error for r in res][:1]}")
        elif all(r.verdict is Verdict.AC for r in res if not r.hidden):
            errors.append(f"{wrong.name} passes every public test")
    if starter_must_fail:
        res = grade_local(folder, (folder / "starter.py").read_text(encoding="utf-8"), expected=expected)
        if all(r.verdict is Verdict.AC for r in res):
            errors.append("the starter code already passes every test")
    return errors
