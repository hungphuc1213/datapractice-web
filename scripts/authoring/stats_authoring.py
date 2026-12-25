# scripts/authoring/stats_authoring.py
"""Authoring helpers for the Statistics course (python problems, problems/stats-*/python-9TN-*).

A problem is described once in Python (tables, data generator, solution, wrong solutions, EN/VI texts);
`write_problem` renders every file of the problem folder:

    problem.yaml, starter.py, solution.py, wrong_solutions/*.py,
    statement.md / statement.vi.md (example output computed from the solution on Test case 1),
    editorial.md / editorial.vi.md, data/{visible,sample_2,sample_3,hidden_1}/<table>.csv

Data: each test gets its own seeded dataset. For Test case 1 the seed is searched (from the base seed
up) until every wrong solution fails it, so the automatic diagnosis can always name the mistake.
`check_problem` then grades the solution (AC on every test) and every wrong solution (WA on at least
one public test) with grader.local, and checks the hidden expected output differs from the public ones.
"""

from __future__ import annotations

import textwrap
from collections.abc import Callable
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np
import pandas as pd

TESTS = ("visible", "sample_2", "sample_3", "hidden_1")
PY_TYPE = {"INTEGER": "int", "BIGINT": "int", "NUMERIC": "float", "TEXT": "str", "DATE": "datetime64", "TIMESTAMP": "datetime64"}
HEADER = "import numpy as np\nimport pandas as pd\n"

STD_NOTES_EN = [
    "Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` "
    "with `NaN`; dates arrive as `datetime64`.",
    "The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).",
    "Your function is graded on Test cases 1-3 (public data, shown with the expected output after you "
    "submit) and on a hidden check with new, private data; do not hardcode values.",
]
STD_NOTES_VI = [
    "Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; "
    "cột ngày là `datetime64`.",
    "Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).",
    "Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) "
    "và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.",
]
DIFF_VI = {"easy": "dễ", "medium": "trung bình", "hard": "khó"}


@dataclass
class Col:
    name: str
    sql_type: str
    en: str
    vi: str


@dataclass
class Table:
    name: str
    cols: list[Col]


@dataclass
class OutCol:
    name: str
    en: str
    vi: str


@dataclass
class Wrong:
    name: str
    bug_en: str
    bug_vi: str
    code: str


@dataclass
class Problem:
    slug: str
    topic: str
    title: str
    title_vi: str
    difficulty: str
    tags: list[str]
    tables: list[Table]
    make: Callable[[np.random.Generator, str], dict[str, pd.DataFrame]]
    context_en: str
    context_vi: str
    req_en: list[str]
    req_vi: list[str]
    output: list[OutCol]
    sort_en: str
    sort_vi: str
    solution: str
    wrongs: list[Wrong]
    approach_en: list[str]
    approach_vi: list[str]
    order_matters: bool = True
    notes_en: list[str] = field(default_factory=list)
    notes_vi: list[str] = field(default_factory=list)
    seed: int = 1
    timeout_s: int = 10

    @property
    def params(self) -> str:
        return ", ".join(t.name for t in self.tables)


def code(body: str) -> str:
    """Solution source: header imports + dedented body."""
    return HEADER + "\n\n" + textwrap.dedent(body).strip() + "\n"


def run_solution(src: str, data: dict[str, pd.DataFrame], tables: list[Table]) -> pd.DataFrame:
    """Run trusted author code in-process on DataFrames typed like the grader loads them."""
    ns: dict[str, object] = {}
    exec(compile(src, "<solution>", "exec"), ns)  # noqa: S102 - trusted author code
    args = [_typed(data[t.name], t) for t in tables]
    return ns["solve"](*args)  # type: ignore[operator]


def _typed(df: pd.DataFrame, table: Table) -> pd.DataFrame:
    out = df.copy()
    for c in table.cols:
        if c.sql_type in ("DATE", "TIMESTAMP"):
            out[c.name] = pd.to_datetime(out[c.name])
    return out


def _csv(df: pd.DataFrame, table: Table) -> str:
    out = df[[c.name for c in table.cols]].copy()
    for c in table.cols:
        if c.sql_type == "DATE":
            out[c.name] = pd.to_datetime(out[c.name]).dt.strftime("%Y-%m-%d")
        elif c.sql_type == "TIMESTAMP":
            out[c.name] = pd.to_datetime(out[c.name]).dt.strftime("%Y-%m-%d %H:%M:%S")
    return out.to_csv(index=False, lineterminator="\n")


def _fmt(v: object) -> str:
    if isinstance(v, float | np.floating):
        if np.isnan(v):
            return ""
        return f"{float(v):.6f}".rstrip("0").rstrip(".")
    if isinstance(v, pd.Timestamp):
        return v.strftime("%Y-%m-%d")
    return str(v)


def _md_table(df: pd.DataFrame, limit: int = 10) -> str:
    rows = df.head(limit)
    lines = ["| " + " | ".join(df.columns) + " |", "|" + "---|" * len(df.columns)]
    lines += ["| " + " | ".join(_fmt(v) for v in r) + " |" for r in rows.itertuples(index=False)]
    return "\n".join(lines)


def _yaml(p: Problem) -> str:
    lines = [
        f"slug: {p.slug}",
        f'title: "{p.title}"',
        f'title_vi: "{p.title_vi}"',
        "type: python",
        f"difficulty: {p.difficulty}",
        f"tags: [{', '.join(p.tags)}]",
        f"timeout_s: {p.timeout_s}",
        "tables:",
    ]
    for t in p.tables:
        lines.append(f"  {t.name}:")
        lines += [f"    {c.name}: {c.sql_type}" for c in t.cols]
    lines += [
        "checker:",
        f"  order_matters: {'true' if p.order_matters else 'false'}",
        "  check_column_names: true",
        "  float_tolerance: 1e-06",
        "  null_equals_zero: false",
        "  required_functions: []",
        "  target_cells: []",
        "tests:",
        "  - {id: visible, hidden: false, weight: 1}",
        "  - {id: sample_2, hidden: false, weight: 1}",
        "  - {id: sample_3, hidden: false, weight: 1}",
        "  - {id: hidden_1, hidden: true, weight: 1}",
    ]
    return "\n".join(lines) + "\n"


def _statement(p: Problem, topic_title: str, example: pd.DataFrame, lang: str) -> str:
    en = lang == "en"
    h = (
        ["Context", "Data", "Function", "Requirements", "Output", "Notes"]
        if en
        else ["Bối cảnh", "Dữ liệu", "Hàm cần viết", "Yêu cầu", "Kết quả", "Ghi chú"]
    )
    title = p.title if en else p.title_vi
    diff = p.difficulty if en else DIFF_VI[p.difficulty]
    meta = (
        f"> Topic: **{topic_title}** · Difficulty: **{diff}** · Language: **Python (pandas)**"
        if en
        else f"> Chủ đề: **{topic_title}** · Độ khó: **{diff}** · Ngôn ngữ: **Python (pandas)**"
    )
    out = [f"# {title}", "", meta, "", f"## {h[0]}", "", p.context_en if en else p.context_vi, "", f"## {h[1]}", ""]
    for t in p.tables:
        out += [f"**`{t.name}`**", "", "| Column | Type | Description |" if en else "| Cột | Kiểu | Mô tả |", "|---|---|---|"]
        out += [f"| `{c.name}` | {PY_TYPE[c.sql_type.split('(')[0]]} | {c.en if en else c.vi} |" for c in t.cols]
        out.append("")
    out += [
        f"## {h[2]}",
        "",
        "Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:"
        if en
        else "Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:",
        "",
        "```python",
        f"def solve({p.params}):",
        "    ...",
        "```",
        "",
        f"## {h[3]}",
        "",
    ]
    out += [f"- {r}" for r in (p.req_en if en else p.req_vi)]
    out += [
        "",
        f"## {h[4]}",
        "",
        "Exact column names, in this order:" if en else "Tên cột chính xác, theo đúng thứ tự:",
        "",
        "| # | Column | Description |" if en else "| # | Cột | Mô tả |",
        "|---|---|---|",
    ]
    out += [f"| {i} | `{c.name}` | {c.en if en else c.vi} |" for i, c in enumerate(p.output, 1)]
    checked = (
        ("**Row order is checked.**" if p.order_matters else "Row order is not checked.")
        if en
        else ("**Thứ tự dòng có được chấm.**" if p.order_matters else "Thứ tự dòng không được chấm.")
    )
    out += ["", f"**{'Sorting' if en else 'Sắp xếp'}:** {p.sort_en if en else p.sort_vi}. {checked}", ""]
    n = len(example)
    shown = min(n, 10)
    out += [
        f"## Example output on the sample data ({shown}/{n} rows)"
        if en
        else f"## Kết quả ví dụ trên dữ liệu mẫu ({shown}/{n} dòng)",
        "",
        _md_table(example),
        "",
        f"## {h[5]}",
        "",
    ]
    out += [f"- {x}" for x in ((p.notes_en + STD_NOTES_EN) if en else (p.notes_vi + STD_NOTES_VI))]
    return "\n".join(out) + "\n"


def _editorial(p: Problem, lang: str) -> str:
    en = lang == "en"
    out = ["## Approach" if en else "## Hướng làm", ""]
    out += [f"{i}. {s}" for i, s in enumerate(p.approach_en if en else p.approach_vi, 1)]
    out += ["", "## Reference solution" if en else "## Lời giải mẫu", "", "```python", p.solution.rstrip(), "```", ""]
    out += ["## Common mistakes" if en else "## Lỗi thường gặp", ""]
    out += [f"- {w.bug_en if en else w.bug_vi}" for w in p.wrongs]
    out += [
        "",
        "## Try it yourself" if en else "## Tự làm lại",
        "",
        "Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and "
        "**Submit**. Reading a solution is not the same as being able to write it."
        if en
        else "Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm "
        "**Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.",
    ]
    return "\n".join(out) + "\n"


def _differs(a: pd.DataFrame, b: pd.DataFrame) -> bool:
    try:
        pd.testing.assert_frame_equal(
            a.reset_index(drop=True), b.reset_index(drop=True), check_dtype=False, atol=1e-6, rtol=1e-6
        )
    except (AssertionError, ValueError, TypeError):
        return True
    return False


def make_data(p: Problem) -> dict[str, dict[str, pd.DataFrame]]:
    """One dataset per test; Test case 1 is searched until every wrong solution fails on it."""
    data: dict[str, dict[str, pd.DataFrame]] = {}
    for i, test in enumerate(TESTS):
        base = p.seed * 1000 + i * 100
        for attempt in range(200 if test == "visible" else 1):
            d = p.make(np.random.default_rng(base + attempt), test)
            if test != "visible":
                break
            good = run_solution(p.solution, d, p.tables)
            if all(_differs(good, _safe(w.code, d, p.tables)) for w in p.wrongs):
                break
        else:
            raise RuntimeError(f"{p.slug}: no visible dataset catches every wrong solution")
        data[test] = d
    return data


def _safe(src: str, d: dict[str, pd.DataFrame], tables: list[Table]) -> pd.DataFrame:
    try:
        return run_solution(src, d, tables)
    except Exception:  # a crashing wrong solution is caught anyway  # noqa: BLE001
        return pd.DataFrame({"__error__": [1]})


def write_problem(p: Problem, root: Path, topic_titles: dict[str, tuple[str, str]]) -> Path:
    folder = root / p.topic / p.slug
    (folder / "wrong_solutions").mkdir(parents=True, exist_ok=True)
    data = make_data(p)
    for test, tables in data.items():
        (folder / "data" / test).mkdir(parents=True, exist_ok=True)
        for t in p.tables:
            (folder / "data" / test / f"{t.name}.csv").write_text(_csv(tables[t.name], t), encoding="utf-8")
    (folder / "problem.yaml").write_text(_yaml(p), encoding="utf-8")
    (folder / "solution.py").write_text(p.solution, encoding="utf-8")
    (folder / "starter.py").write_text(
        HEADER + f"\n\ndef solve({p.params}):\n    # Write your pandas code here and return a DataFrame\n"
        "    result = pd.DataFrame()\n    return result\n",
        encoding="utf-8",
    )
    for w in p.wrongs:
        (folder / "wrong_solutions" / f"{w.name}.py").write_text(
            f"# Expected verdict: WA\n# Bug: {w.bug_en}\n# Bug (vi): {w.bug_vi}\n" + w.code, encoding="utf-8"
        )
    example = run_solution(p.solution, data["visible"], p.tables)
    en_title, vi_title = topic_titles[p.topic]
    (folder / "statement.md").write_text(_statement(p, en_title, example, "en"), encoding="utf-8")
    (folder / "statement.vi.md").write_text(_statement(p, vi_title, example, "vi"), encoding="utf-8")
    (folder / "editorial.md").write_text(_editorial(p, "en"), encoding="utf-8")
    (folder / "editorial.vi.md").write_text(_editorial(p, "vi"), encoding="utf-8")
    return folder


def check_problem(folder: Path) -> list[str]:
    """Problems found by grading the folder with grader.local (empty list = OK)."""
    from grader.local import compute_expected, grade_local
    from grader.verdict import Verdict

    errors: list[str] = []
    expected = compute_expected(folder)
    public = [k for k in expected if k != "hidden_1"]
    if not all(_differs(expected["hidden_1"], expected[k]) for k in public):
        errors.append("hidden expected output equals a public one")
    solution = (folder / "solution.py").read_text(encoding="utf-8")
    if any(r.verdict is not Verdict.AC for r in grade_local(folder, solution, expected=expected)):
        errors.append("solution is not AC on every test")
    for wrong in sorted((folder / "wrong_solutions").glob("*.py")):
        res = grade_local(folder, wrong.read_text(encoding="utf-8"), expected=expected)
        crashed = sorted({r.verdict.value for r in res if r.verdict not in (Verdict.AC, Verdict.WA)})
        if crashed:  # validate_problems expects WA, not a crash (e.g. a missing module in the sandbox)
            errors.append(f"{wrong.name} ends in {', '.join(crashed)} instead of WA")
        elif all(r.verdict is Verdict.AC for r in res if not r.hidden):
            errors.append(f"{wrong.name} passes every public test")
    return errors
