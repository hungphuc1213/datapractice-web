# scripts/authoring/excel_authoring.py
# ruff: noqa: E501  (statement / editorial templates hold long EN/VI sentences)
"""Shared helpers to author Excel problems (problem-as-code, architecture §3; format: grader/excel/template.py).

A topic generator (e.g. gen_excel_essentials.py) declares its problems as `ExcelProblem` objects:
data builder per test, template, reference answer (formulas), wrong answers with bug notes, a pandas
reference that computes the expected answer table independently, and the EN/VI texts. `write_topic()`
renders every file of every problem.

Two independent computations protect the expected answers:
  - sync / validate compute them with Univer from solution_formulas.json (what learners are graded on)
  - the generator computes them with pandas (Excel-style rounding) to render the statement examples
`check_topic()` (``--check``, needs the Excel engine: run it in the tools container) compares both on
every test and fails on any difference, so a wrong formula or a wrong example never ships.
"""

from __future__ import annotations

import csv
import json
import math
import random
import shutil
import sys
from collections.abc import Callable
from dataclasses import dataclass, field
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path
from typing import Any

import pandas as pd
import yaml

# Excel problems have 3 public test cases (decision 2026-11-18, revised): Test case i checks Requirement i
# and catches its trap (problem.yaml tests[].focus / traps); the data of test i is built to expose it.
TESTS = ("visible", "sample_2", "sample_3")
TEST_SEEDS = {"visible": 11, "sample_2": 23, "sample_3": 37}

Row = list[Any]
Tables = dict[str, list[dict[str, Any]]]


# --- numbers -------------------------------------------------------------------------------------


def xround(x: float, digits: int = 0) -> float:
    """Excel ROUND: half away from zero on the 15-significant-digit value."""
    d = Decimal(format(x, ".15g"))
    q = Decimal(1).scaleb(-digits)
    sign = -1 if d < 0 else 1
    return float(sign * abs(d).quantize(q, rounding=ROUND_HALF_UP))


def near_half(x: float, digits: int = 0) -> bool:
    """True when ROUND(x, digits) sits on a .5 boundary (float noise could flip it): avoid such data."""
    scaled = abs(x) * 10**digits
    return abs(scaled - math.floor(scaled) - 0.5) < 1e-6


def money(rng: random.Random, lo: float, hi: float) -> float:
    return round(rng.uniform(lo, hi), 2)


# --- texts ---------------------------------------------------------------------------------------


@dataclass(frozen=True)
class Col:
    """A column of a data sheet or of the answer table."""

    name: str
    type: str  # POSTGRES type for data sheets; "number" | "text" | "date" for the answer
    en: str
    vi: str


@dataclass
class Sheet:
    name: str
    columns: list[Col]
    rows_note_en: str = ""  # e.g. "10 products (rows 2-11) on every test"
    rows_note_vi: str = ""


@dataclass
class ExcelProblem:
    slug: str
    title: str
    title_vi: str
    difficulty: str
    tags: list[str]
    sheets: list[Sheet]
    build: Callable[[random.Random, int], Tables]  # data of test i (0, 1, 2): test i exposes rules[i]
    template: dict[str, Any]
    target: str
    answer_cols: list[Col]
    solution: dict[str, str]
    wrong: dict[str, tuple[str, str, dict[str, str]]]  # name -> (bug EN, bug VI, formulas)
    reference: Callable[[dict[str, pd.DataFrame]], pd.DataFrame]
    context_en: str
    context_vi: str
    # Exactly 3 requirements, one per test case: (EN, VI, name of the wrong solution it catches).
    rules: list[tuple[str, str, str]]
    approach_en: list[str]
    approach_vi: list[str]
    insight_en: str
    insight_vi: str
    required_functions: list[str] = field(default_factory=list)
    layout_en: str = ""  # extra sentence for the Answer sheet section (e.g. one row per product)
    layout_vi: str = ""
    order_note_en: str = "Rows follow the data sheet (Answer row 2 = data row 2)."
    order_note_vi: str = "Các dòng theo đúng thứ tự của sheet dữ liệu (dòng 2 của Answer = dòng 2 dữ liệu)."
    order_matters: bool = True
    # Unrounded values behind every ROUND of the answer, as (value, digits): data on a .5 boundary is re-drawn.
    round_inputs: Callable[[dict[str, pd.DataFrame]], list[tuple[float, int]]] | None = None


TYPE_LABEL = {
    "INTEGER": ("number (integer)", "số (nguyên)"),
    "NUMERIC(8,2)": ("number (2 decimals)", "số (2 chữ số thập phân)"),
    "NUMERIC(10,2)": ("number (2 decimals)", "số (2 chữ số thập phân)"),
    "NUMERIC(5,3)": ("number", "số"),
    "TEXT": ("text", "văn bản"),
    "DATE": ("date", "ngày"),
    "TIMESTAMP": ("date and time", "ngày giờ"),
    "BOOLEAN": ("TRUE / FALSE", "TRUE / FALSE"),
}


def _letter(i: int) -> str:
    out, n = "", i + 1
    while n:
        n, rem = divmod(n - 1, 26)
        out = chr(65 + rem) + out
    return out


def fmt_cell(v: Any) -> str:
    if v is None or (isinstance(v, float) and math.isnan(v)):
        return ""
    if isinstance(v, bool):
        return "TRUE" if v else "FALSE"
    if isinstance(v, float):
        if v.is_integer():
            return str(int(v))
        return f"{v:.6f}".rstrip("0").rstrip(".")
    return str(v)


def _serial_to_iso(v: Any) -> Any:
    import datetime as _dt

    try:
        return (_dt.date(1899, 12, 30) + _dt.timedelta(days=int(v))).isoformat()
    except (TypeError, ValueError):
        return v


def md_table(df: pd.DataFrame) -> str:
    head = "| " + " | ".join(str(c) for c in df.columns) + " |"
    sep = "|" + "---|" * len(df.columns)
    rows = ["| " + " | ".join(fmt_cell(v) for v in row) + " |" for row in df.itertuples(index=False)]
    return "\n".join([head, sep, *rows])


TOPIC_TITLE = {"en": "", "vi": ""}  # set by the topic generator


def statement(p: ExcelProblem, example: pd.DataFrame, lang: str) -> str:
    vi = lang == "vi"
    diff = {"easy": "dễ", "medium": "trung bình", "hard": "khó"}[p.difficulty] if vi else p.difficulty
    L: list[str] = [f"# {p.title_vi if vi else p.title}", ""]
    L.append(
        f"> Chủ đề: **{TOPIC_TITLE['vi']}** · Độ khó: **{diff}** · Công cụ: **Excel (công thức)**"
        if vi
        else f"> Topic: **{TOPIC_TITLE['en']}** · Difficulty: **{diff}** · Tool: **Excel (formulas)**"
    )
    L += ["", "## Bối cảnh" if vi else "## Context", "", p.context_vi if vi else p.context_en, ""]
    L += ["## Dữ liệu" if vi else "## Data", ""]
    for sh in p.sheets:
        note = sh.rows_note_vi if vi else sh.rows_note_en
        L.append(f"**Sheet `{sh.name}`**" + (f" — {note}" if note else ""))
        L.append("")
        L.append("| Cột | Tên | Kiểu | Mô tả |" if vi else "| Column | Name | Type | Description |")
        L.append("|---|---|---|---|")
        for i, c in enumerate(sh.columns):
            t_en, t_vi = TYPE_LABEL.get(c.type, (c.type.lower(), c.type.lower()))
            L.append(f"| {_letter(i)} | `{c.name}` | {t_vi if vi else t_en} | {c.vi if vi else c.en} |")
        L.append("")
    editable = ", ".join(p.template["editable"])
    L += ["## Sheet Answer" if vi else "## Answer sheet", ""]
    L.append(
        f"Điền công thức vào các ô được tô màu **{editable}** trên sheet `Answer`. Dòng 1 đã có sẵn nhãn cột."
        if vi
        else f"Fill the highlighted cells **{editable}** of the `Answer` sheet with formulas. Row 1 already holds the labels."
    )
    layout = p.layout_vi if vi else p.layout_en
    if layout:
        L[-1] += " " + layout
    L += ["", "## Yêu cầu" if vi else "## Requirements", ""]
    L += [f"- {(r_vi if vi else r_en)}" for r_en, r_vi, _ in p.rules]
    L += ["", "## Kết quả" if vi else "## Output", ""]
    L.append("Bảng đáp án (vùng " + p.target + "), đúng tên và thứ tự cột:" if vi else f"Answer table (range {p.target}), exact column names in this order:")
    L += ["", "| # | Cột | Mô tả |" if vi else "| # | Column | Description |", "|---|---|---|"]
    for i, c in enumerate(p.answer_cols, 1):
        L.append(f"| {i} | `{c.name}` | {c.vi if vi else c.en} |")
    L += ["", f"**{'Thứ tự dòng' if vi else 'Row order'}:** {p.order_note_vi if vi else p.order_note_en}", ""]
    n = len(example)
    shown = example.copy()
    for c in p.answer_cols:  # date answers are Excel serial numbers: show them as dates in the statement
        if c.type == "date" and c.name in shown:
            shown[c.name] = [_serial_to_iso(v) for v in shown[c.name]]
    L += [
        f"## Kết quả ví dụ trên dữ liệu mẫu ({n}/{n} dòng)" if vi else f"## Example output on the sample data ({n}/{n} rows)",
        "",
        md_table(shown),
        "",
    ]
    L += ["## Ghi chú" if vi else "## Notes", ""]
    if vi:
        L.append(
            "- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. "
            "Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó."
        )
        L.append("- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.")
        if p.required_functions:
            fns = ", ".join(f"`{f}`" for f in p.required_functions)
            L.append(f"- Hàm bắt buộc: {fns} (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).")
        L.append("- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).")
    else:
        L.append(
            "- There are 3 test cases with the same layout (same number of rows) but different values; your formulas "
            "are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose "
            "the usual mistake for that requirement."
        )
        L.append("- Reference cells instead of typing numbers: typed numbers can only match one dataset.")
        if p.required_functions:
            fns = ", ".join(f"`{f}`" for f in p.required_functions)
            L.append(f"- Required functions: {fns} (an answer that does not use them is not accepted, even if the numbers match).")
        L.append("- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).")
    return "\n".join(L) + "\n"


def answer_json(formulas: dict[str, str], notes: tuple[str, str] | None = None) -> str:
    data: dict[str, str] = {}
    if notes:
        data["bug"], data["bug_vi"] = notes
    data.update(formulas)
    return json.dumps(data, indent=2, ensure_ascii=False) + "\n"


def editorial(p: ExcelProblem, lang: str) -> str:
    vi = lang == "vi"
    L = ["## Cách làm" if vi else "## Approach", ""]
    L += [f"{i}. {s}" for i, s in enumerate(p.approach_vi if vi else p.approach_en, 1)]
    L += ["", "## Lời giải tham khảo" if vi else "## Reference answer", ""]
    L.append(
        "Công thức của từng ô (nút **Nạp vào sheet** đưa thẳng vào sheet):"
        if vi
        else "Formula of each cell (the **Load into sheet** button puts them on the sheet):"
    )
    L += ["", "```json", json.dumps(p.solution, indent=2, ensure_ascii=False), "```", ""]
    L += ["## Lỗi thường gặp" if vi else "## Common mistakes", ""]
    L += [f"- {(p.wrong[name][1] if vi else p.wrong[name][0])}" for _, _, name in p.rules]
    L += ["", "## Tự làm lại" if vi else "## Try it yourself", ""]
    L.append(
        "Đóng tab này, tự gõ lại công thức trên sheet, **Run** trên dữ liệu mẫu rồi **Submit**. Đọc lời giải khác với tự viết được."
        if vi
        else "Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it."
    )
    return "\n".join(L) + "\n"


# --- compact builders (topics 2-8) -----------------------------------------------------------------


def letter(i: int) -> str:
    """0 -> A, 1 -> B…"""
    return _letter(i)


def per_row(rows: range, **cols: str) -> dict[str, str]:
    """{"A2": formula with {r} -> 2, ...} for every row and column letter given."""
    return {f"{col}{r}": f.replace("{r}", str(r)) for r in rows for col, f in cols.items()}


def tpl(labels: list[str], editable: str, columns: dict[str, dict[str, Any]] | None = None) -> dict[str, Any]:
    out: dict[str, Any] = {
        "version": 1,
        "answer_sheet": "Answer",
        "cells": {f"{_letter(i)}1": label for i, label in enumerate(labels)},
        "editable": [editable],
    }
    if columns:
        out["columns"] = columns
    return out


def rowwise(
    *,
    rows: range,
    cols: list[tuple[Col, str]],
    wrong: dict[str, tuple[str, str, dict[str, str]]],
    formats: dict[str, dict[str, Any]] | None = None,
    **kw: Any,
) -> ExcelProblem:
    """One answer row per data row. `cols` = [(answer column, formula with {r})]; a wrong solution only lists
    the columns it changes ({letter: formula with {r}}), the others come from the solution."""
    base = {_letter(i): f for i, (_, f) in enumerate(cols)}
    last = rows[-1]
    end = _letter(len(cols) - 1)
    return ExcelProblem(
        template=tpl([c.name for c, _ in cols], f"A{rows[0]}:{end}{last}", formats),
        target=f"A1:{end}{last}",
        answer_cols=[c for c, _ in cols],
        solution=per_row(rows, **base),
        wrong={n: (en, vi, per_row(rows, **(base | ch))) for n, (en, vi, ch) in wrong.items()},
        **kw,
    )


def by_label(
    *,
    labels: list[Any],
    label_col: Col,
    cols: list[tuple[Col, str]],
    wrong: dict[str, tuple[str, str, dict[str, str]]],
    formats: dict[str, dict[str, Any]] | None = None,
    **kw: Any,
) -> ExcelProblem:
    """A small report: column A holds fixed labels (template constants: regions, months…), the learner fills
    one formula per column (with {r}) from column B on. Wrong solutions list the letters they change."""
    rows = range(2, len(labels) + 2)
    base = {_letter(i + 1): f for i, (_, f) in enumerate(cols)}
    end = _letter(len(cols))
    template = tpl([label_col.name] + [c.name for c, _ in cols], f"B2:{end}{rows[-1]}", formats)
    template["cells"].update({f"A{r}": v for r, v in zip(rows, labels, strict=True)})
    kw.setdefault("order_note_en", "One row per label of column A (already filled in).")
    kw.setdefault("order_note_vi", "Mỗi nhãn ở cột A một dòng (đã điền sẵn).")
    return ExcelProblem(
        template=template,
        target=f"A1:{end}{rows[-1]}",
        answer_cols=[label_col] + [c for c, _ in cols],
        solution=per_row(rows, **base),
        wrong={n: (en, vi, per_row(rows, **(base | ch))) for n, (en, vi, ch) in wrong.items()},
        **kw,
    )


def summary(
    *,
    cols: list[tuple[Col, str]],
    wrong: dict[str, tuple[str, str, dict[str, str]]],
    formats: dict[str, dict[str, Any]] | None = None,
    **kw: Any,
) -> ExcelProblem:
    """One answer row (row 2): `cols` = [(answer column, formula)]; wrong solutions list changed letters only."""
    base = {f"{_letter(i)}2": f for i, (_, f) in enumerate(cols)}
    end = _letter(len(cols) - 1)
    kw.setdefault("order_note_en", "One row (row 2).")
    kw.setdefault("order_note_vi", "Một dòng (dòng 2).")
    return ExcelProblem(
        template=tpl([c.name for c, _ in cols], f"A2:{end}2", formats),
        target=f"A1:{end}2",
        answer_cols=[c for c, _ in cols],
        solution=base,
        wrong={n: (en, vi, base | {f"{k}2": v for k, v in ch.items()}) for n, (en, vi, ch) in wrong.items()},
        **kw,
    )


def table(
    *,
    rows: range,
    cols: list[Col],
    solution: dict[str, str],
    wrong: dict[str, tuple[str, str, dict[str, str]]],
    formats: dict[str, dict[str, Any]] | None = None,
    editable_rows: int | None = None,
    **kw: Any,
) -> ExcelProblem:
    """Free-form answer table (e.g. a spilled dynamic array or a small report): the solution is given cell by
    cell; wrong solutions replace or add cells (an empty string removes a cell)."""
    end = _letter(len(cols) - 1)
    last = rows[-1]

    def apply(ch: dict[str, str]) -> dict[str, str]:
        out = dict(solution)
        for k, v in ch.items():
            if v == "":
                out.pop(k, None)
            else:
                out[k] = v
        return out

    return ExcelProblem(
        template=tpl([c.name for c in cols], f"A{rows[0]}:{end}{last}", formats),
        target=f"A1:{end}{last}",
        answer_cols=cols,
        solution=solution,
        wrong={n: (en, vi, apply(ch)) for n, (en, vi, ch) in wrong.items()},
        **kw,
    )


def serial(d: Any) -> int:
    """Excel serial number of a date (1900 system)."""
    import datetime as _dt

    if isinstance(d, str):
        d = _dt.date.fromisoformat(d)
    return (d - _dt.date(1899, 12, 30)).days


# --- data + files --------------------------------------------------------------------------------


def frames(p: ExcelProblem, tables: Tables) -> dict[str, pd.DataFrame]:
    return {sh.name: pd.DataFrame(tables[sh.name], columns=[c.name for c in sh.columns]) for sh in p.sheets}


def build_tests(p: ExcelProblem) -> dict[str, Tables]:
    """Data of the 4 tests. Re-draws a test whose reference result sits on a rounding boundary."""
    out: dict[str, Tables] = {}
    for idx, test in enumerate(TESTS):
        base = TEST_SEEDS[test] * 1000 + sum(map(ord, p.slug))
        for attempt in range(200):
            tables = p.build(random.Random(base + attempt), idx)
            fr = frames(p, tables)
            if p.round_inputs and any(near_half(v, d) for v, d in p.round_inputs(fr)):
                continue
            ref = p.reference(fr)
            if any(_same(ref, p.reference(frames(p, t))) for t in out.values()):
                continue  # every test must give a different answer (anti hard-coding)
            out[test] = tables
            break
        else:
            raise RuntimeError(f"{p.slug}: could not draw data for {test}")
    return out


def _same(a: pd.DataFrame, b: pd.DataFrame) -> bool:
    return a.shape == b.shape and all(fmt_cell(x) == fmt_cell(y) for x, y in zip(a.values.ravel(), b.values.ravel(), strict=True))


def write_csv(path: Path, columns: list[Col], rows: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="\n") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow([c.name for c in columns])
        for r in rows:
            w.writerow(["" if r.get(c.name) is None else fmt_cell(r[c.name]) for c in columns])


def _write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


def write_problem(topic_dir: Path, p: ExcelProblem) -> None:
    if len(p.rules) != len(TESTS) or any(name not in p.wrong for _, _, name in p.rules):
        raise ValueError(f"{p.slug}: needs {len(TESTS)} rules, each naming one of its wrong solutions")
    root = topic_dir / p.slug
    if root.exists():
        shutil.rmtree(root)
    tests = build_tests(p)
    for test, tables in tests.items():
        for sh in p.sheets:
            write_csv(root / "data" / test / f"{sh.name}.csv", sh.columns, tables[sh.name])
    spec = {
        "slug": p.slug,
        "title": p.title,
        "title_vi": p.title_vi,
        "type": "excel",
        "difficulty": p.difficulty,
        "tags": p.tags,
        "timeout_s": 10,
        "tables": {sh.name: {c.name: c.type for c in sh.columns} for sh in p.sheets},
        "checker": {
            "order_matters": p.order_matters,
            "check_column_names": True,
            "float_tolerance": 1e-06,
            "null_equals_zero": False,
            "required_functions": p.required_functions,
            "target_cells": [p.target],
        },
        "tests": [
            {"id": t, "hidden": False, "weight": 1, "focus": i + 1, "traps": [p.rules[i][2]]} for i, t in enumerate(TESTS)
        ],
    }
    _write(root / "problem.yaml", yaml.safe_dump(spec, sort_keys=False, allow_unicode=True, width=200))
    _write(root / "template.json", json.dumps(p.template, indent=2, ensure_ascii=False) + "\n")
    _write(root / "solution_formulas.json", answer_json(p.solution))
    for name, (b_en, b_vi, formulas) in p.wrong.items():
        _write(root / "wrong_solutions" / f"{name}.json", answer_json(formulas, (b_en, b_vi)))
    example = p.reference(frames(p, tests["visible"]))
    _write(root / "statement.md", statement(p, example, "en"))
    _write(root / "statement.vi.md", statement(p, example, "vi"))
    _write(root / "editorial.md", editorial(p, "en"))
    _write(root / "editorial.vi.md", editorial(p, "vi"))
    _write(root / "insight.md", p.insight_en + "\n")
    _write(root / "insight.vi.md", p.insight_vi + "\n")


def write_topic(topic_dir: Path, topic: dict[str, Any], problems: list[ExcelProblem]) -> None:
    topic_dir.mkdir(parents=True, exist_ok=True)
    _write(topic_dir / "topic.yaml", yaml.safe_dump(topic, sort_keys=False, allow_unicode=True, width=200))
    for p in problems:
        write_problem(topic_dir, p)
        print(f"wrote {p.slug}")


def check_topic(topic_dir: Path, problems: list[ExcelProblem]) -> int:
    """Univer (grader) vs pandas reference on every test of every problem. Needs the Excel engine."""
    from grader.compare import compare_frames
    from grader.loader import load_problem_dir
    from grader.local import compute_expected, run_code

    failures = 0
    for p in problems:
        prob = load_problem_dir(topic_dir / p.slug)
        expected = compute_expected(prob)
        for test, tables in build_tests(p).items():
            ref = p.reference(frames(p, tables))
            verdict, reason = compare_frames(expected[test], ref, prob.spec.checker, include_details=True)
            if verdict.value != "AC":
                failures += 1
                print(f"MISMATCH {p.slug} [{test}]: {reason}\n  Univer:\n{expected[test]}\n  pandas:\n{ref}")
        # Each trap (wrong solution) must fail the test built to expose it.
        for i, test in enumerate(TESTS):
            name = p.rules[i][2]
            code = (topic_dir / p.slug / "wrong_solutions" / f"{name}.json").read_text(encoding="utf-8")
            try:
                out = run_code(prob, code, test)
            except Exception:  # noqa: BLE001 - an error is a failing answer, which is what we want
                continue
            verdict, _ = compare_frames(expected[test], out, prob.spec.checker, include_details=True)
            if verdict.value == "AC":
                failures += 1
                print(f"TRAP NOT CAUGHT {p.slug} [{test}]: wrong solution {name!r} is accepted on its own test")
        print(f"checked {p.slug}: {'ok' if not failures else 'see above'}")
    print("ALL MATCH" if failures == 0 else f"{failures} problem(s)")
    return 1 if failures else 0


def main(topic_slug: str, topic: dict[str, Any], problems: list[ExcelProblem], argv: list[str] | None = None) -> int:
    import argparse

    parser = argparse.ArgumentParser(description=f"Generate the Excel topic {topic_slug}")
    parser.add_argument("--root", type=Path, default=Path("problems"))
    parser.add_argument("--check", action="store_true", help="compare Univer results with the pandas reference")
    args = parser.parse_args(argv)
    topic_dir = args.root / topic_slug
    if args.check:
        sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "packages" / "grader"))
        return check_topic(topic_dir, problems)
    write_topic(topic_dir, topic, problems)
    return 0
