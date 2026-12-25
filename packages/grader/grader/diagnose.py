# packages/grader/grader/diagnose.py
"""Explain a wrong answer to the learner, using the VISIBLE test only (architecture §8).

Two sources, used by the worker after a WA submission:
  1. Known mistakes: the output of each `wrong_solutions/*` on the visible test is stored at sync
     time. `matches_output` tells whether the learner's visible output equals one of them; the
     author's `-- Bug:` note then explains exactly what went wrong.
  2. Heuristics (`visible_hints`): compare the learner's visible output with the visible expected
     output (both are already public: Run shows them side by side) and describe the difference
     in plain words: missing / extra / duplicate rows, NULL vs 0, rounding, text formatting...

Nothing here ever looks at hidden tests. For a submission that passes the visible test but fails
a hidden one, `HIDDEN_HINTS` gives a generic edge-case checklist (no data involved).
"""

from __future__ import annotations

import json
import math
import re
from collections import Counter
from dataclasses import asdict, dataclass, field
from pathlib import Path

import pandas as pd

from grader.compare import compare_frames
from grader.explain import align_rows
from grader.normalize import Cell, frame_rows, normalize_column_name, normalize_frame
from grader.spec import CheckerConfig
from grader.verdict import Verdict

_BUG_RE = re.compile(r"(?:--|#)\s*Bug:\s*(.+)")
_BUG_VI_RE = re.compile(r"(?:--|#)\s*Bug\s*\(vi\):\s*(.+)")
MAX_HINTS = 3
Lang = str  # problem type: "sql" | "python" | "excel", or "pyfunc" (python problem with checker.function)


@dataclass(frozen=True)
class Hint:
    """One diagnosis line. `message` is English; the web renders `code` + `params` in the learner's language."""

    code: str
    message: str
    params: dict[str, str] = field(default_factory=dict)

    def as_dict(self) -> dict[str, object]:
        return asdict(self)


# English templates per hint code, with a pandas variant where the advice differs from SQL.
# Keep in sync with apps/web/src/lib/i18n-diagnosis.ts (EN + VI rendering).
_MESSAGES: dict[str, dict[Lang, str]] = {
    "hidden_edge_cases": {
        "sql": "Your query passes Test cases 1-3 but fails the hidden check (new, private data). "
        "Make sure nothing is hard-coded from the public data, then check the edge cases:",
        "python": "Your code passes Test cases 1-3 but fails the hidden check (new, private data). "
        "Make sure nothing is hard-coded from the public data, then check the edge cases:",
    },
    "nulls": {
        "sql": "NULL values: COUNT(col) vs COUNT(*), NOT IN with NULL, NULL in WHERE / JOIN conditions.",
        "python": "Missing values: NaN in sum / mean / count (count() skips NaN, size() does not), "
        "comparisons with NaN are always False, merge keys with NaN.",
    },
    "ties_boundaries": {
        "sql": "Ties and boundaries: >= vs >, BETWEEN includes both ends, RANK vs ROW_NUMBER.",
        "python": "Ties and boundaries: >= vs >, between(..., inclusive=...), rank(method='min' / 'dense' / 'first').",
    },
    "empty_groups": {
        "sql": "Groups or rows with no match: LEFT JOIN + COALESCE(..., 0) instead of INNER JOIN.",
        "python": "Groups or rows with no match: merge(how='left') + fillna(0), or reindex with every category.",
    },
    "hardcoding": {
        "sql": "Do not hardcode values (ids, dates, names) seen in the sample data.",
        "python": "Do not hardcode values (ids, dates, names) seen in the sample data.",
    },
    "column_order": {
        "sql": "Right columns, wrong order. Expected order: {cols}.",
        "python": "Right columns, wrong order. Expected order: {cols}. Select them with df[[...]].",
    },
    "columns": {
        "sql": "Check the output columns ({detail}). Use the exact names and order of the Output table, "
        "with AS aliases where needed.",
        "python": "Check the output columns ({detail}). Use the exact names and order of the Output table: "
        "rename(columns=...), df[[...]], and reset_index() so group keys become columns.",
    },
    "duplicates": {
        "sql": "Your result has duplicate rows ({n_act} rows, {n_exp} expected). "
        "A JOIN may multiply rows, or DISTINCT / GROUP BY is missing.",
        "python": "Your result has duplicate rows ({n_act} rows, {n_exp} expected). "
        "A merge may multiply rows (duplicate keys), or drop_duplicates() / groupby is missing.",
    },
    "extra_rows": {
        "sql": "Your result has more rows than expected ({n_act} vs {n_exp}). "
        "A filter may be missing or too loose (status, dates, NULLs), or UNION ALL is used where duplicates must be removed.",
        "python": "Your result has more rows than expected ({n_act} vs {n_exp}). "
        "A filter may be missing or too loose (mask conditions, dates, NaN), or concat kept duplicates.",
    },
    "no_rows": {
        "sql": "Your query returns no rows. A condition is never true: check `= NULL` "
        "(use IS NULL), NOT IN with NULLs, or a filter on the wrong side of a LEFT JOIN.",
        "python": "Your result is empty. A mask is never True: test missing values with isna(), "
        "check text case / spaces, and combine conditions with & and | (with parentheses).",
    },
    "missing_rows": {
        "sql": "Your result has fewer rows than expected ({n_act} vs {n_exp}). "
        "A filter may be too strict (> vs >=, BETWEEN bounds), an INNER JOIN may drop unmatched rows "
        "(LEFT JOIN?), or a WHERE condition removes NULLs.",
        "python": "Your result has fewer rows than expected ({n_act} vs {n_exp}). "
        "A filter may be too strict (> vs >=), merge(how='inner') may drop unmatched rows (how='left'?), "
        "groupby drops NaN keys (dropna=False), or dropna() removes rows.",
    },
    "values_too": {
        "sql": "Some of the rows you return also have different values.",
        "python": "Some of the rows you return also have different values.",
    },
    "order": {
        "sql": "All rows are correct but in the wrong order. Check ORDER BY: columns, ASC/DESC, "
        "the tie-breaker column, and NULLS FIRST / LAST.",
        "python": "All rows are correct but in the wrong order. Check sort_values: columns, ascending=, "
        "the tie-breaker column, and na_position.",
    },
    "column_null_zero": {
        "sql": "Column `{col}` shows NULL where 0 is expected (or the opposite). "
        "An aggregate over no rows returns NULL: wrap it with COALESCE(..., 0), or count with COUNT(col).",
        "python": "Column `{col}` shows NaN where 0 is expected (or the opposite). "
        "After a merge or reindex, fill gaps with fillna(0); count rows with size() or count() as the task asks.",
    },
    "column_null": {
        "sql": "Column `{col}` has NULL values where a value is expected (or the opposite). "
        "Check LEFT JOIN matches and how NULLs are handled.",
        "python": "Column `{col}` has NaN where a value is expected (or the opposite). "
        "Check the merge keys and how= option, and how missing values are filled or dropped.",
    },
    "column_rounding": {
        "sql": "Column `{col}` is off by a rounding difference. Check ROUND(x, n) and avoid integer division "
        "(use 100.0 * a / b, or cast to numeric).",
        "python": "Column `{col}` is off by a rounding difference. Check round(n), and round after "
        "aggregating, not before (or the opposite, as the task says).",
    },
    "column_sign": {
        "sql": "Column `{col}` has the right size but the wrong sign: the subtraction is probably reversed.",
        "python": "Column `{col}` has the right size but the wrong sign: the subtraction is probably reversed.",
    },
    "column_number": {
        "sql": "Column `{col}` has different numbers. Re-check which rows are included in the calculation "
        "(filters, JOIN conditions, status values) and the aggregate you use.",
        "python": "Column `{col}` has different numbers. Re-check which rows are included (masks, merge keys, "
        "status values) and the aggregation (sum / mean / nunique / count).",
    },
    "column_text_format": {
        "sql": "Column `{col}` differs only in letter case or spaces. Use TRIM / LOWER / INITCAP as the task asks.",
        "python": "Column `{col}` differs only in letter case or spaces. Use .str.strip() / .str.lower() / "
        ".str.title() as the task asks.",
    },
    "column_text": {
        "sql": "Column `{col}` has different text values. Check the mapping / CASE WHEN labels and the source column.",
        "python": "Column `{col}` has different text values. Check the map() / np.select labels and the source column.",
    },
    "column_other": {
        "sql": "Column `{col}` has values of a different type than expected. Check casts (::date, ::numeric, ::text).",
        "python": "Column `{col}` has values of a different type than expected. Check astype(...), "
        "pd.to_datetime and dt.strftime.",
    },
    "draft_same": {
        "sql": "Your result is still identical to the AI draft, so its main mistake is not fixed yet. Compare each "
        "column with the example output: the column that differs shows which line of the query to read again.",
    },
    "values": {
        "sql": "Some values differ from the expected output. Compare your output with the example row by row.",
        "python": "Some values differ from the expected output. Compare your output with the example row by row.",
    },
}


# Excel variants (formulas on the web sheet). Keep in sync with apps/web/src/lib/i18n-diagnosis.ts.
_EXCEL_MESSAGES: dict[str, str] = {
    "hidden_edge_cases": "Your formulas pass Test cases 1-3 but fail the hidden check (new, private data). "
    "Make sure nothing is typed in by hand from the sample data, then check the edge cases:",
    "nulls": "Blank cells: COUNT skips text and blanks, COUNTA counts text, AVERAGE ignores blanks; "
    'compare with "" to test for an empty cell.',
    "ties_boundaries": 'Ties and boundaries: ">=" vs ">" in criteria, both ends of a date range, equal values.',
    "empty_groups": "Groups with no rows: SUMIFS / COUNTIFS return 0, AVERAGEIFS returns #DIV/0! "
    "(wrap it with IFERROR).",
    "hardcoding": "Do not type values (totals, names, dates) seen in the sample data: reference the data sheets.",
    "column_order": "Right columns, wrong order. Expected order: {cols}.",
    "columns": "Check the answer columns ({detail}).",
    "duplicates": "Your answer has duplicate rows ({n_act} rows, {n_exp} expected). Use UNIQUE or check the criteria.",
    "extra_rows": "Your answer has more rows than expected ({n_act} vs {n_exp}). "
    "A criterion may be missing or too loose.",
    "no_rows": "Your answer is empty. Fill the highlighted cells with formulas (they start with =).",
    "missing_rows": "Your answer has fewer rows than expected ({n_act} vs {n_exp}). Fill every highlighted row, "
    "or loosen a criterion that is too strict.",
    "values_too": "Some of the rows you return also have different values.",
    "order": "All rows are correct but in the wrong order. Check the sort column, ascending / descending and ties.",
    "column_null_zero": "Column `{col}` is blank where 0 is expected (or the opposite). Check IF(..., \"\", 0) "
    "and cells left empty.",
    "column_null": "Column `{col}` has blank cells where a value is expected (or the opposite). "
    "Check that every highlighted cell has a formula and lookups find a match.",
    "column_rounding": "Column `{col}` is off by a rounding difference. Use ROUND(x, n) as the task asks, "
    "on the final result.",
    "column_sign": "Column `{col}` has the right size but the wrong sign: the subtraction is probably reversed.",
    "column_number": "Column `{col}` has different numbers. Re-check the ranges ($ anchors when you fill down), "
    "the criteria and the function you use.",
    "column_text_format": "Column `{col}` differs only in letter case or spaces. Use TRIM / UPPER / LOWER / PROPER "
    "as the task asks.",
    "column_text": "Column `{col}` has different text values. Check the IF / IFS labels (exact spelling) and "
    "the source column.",
    "column_other": "Column `{col}` has values of a different type than expected (number vs text, or an error "
    "like #N/A / #DIV/0!).",
    "values": "Some values differ from the expected output. Compare your answer with the example cell by cell.",
}
for _code, _text in _EXCEL_MESSAGES.items():
    _MESSAGES[_code]["excel"] = _text

# Function problems (python pyfunc mode): advice about plain lists / dicts, not pandas.
_PYFUNC_MESSAGES: dict[str, str] = {
    'hidden_edge_cases': 'Your function passes Test cases 1-3 but fails the hidden check (new, private data). Make sure nothing is hard-coded from the public data, then check the edge cases:',
    'nulls': 'Missing values: an argument may contain None. Skip it or treat it as the task says before adding, comparing or calling string methods.',
    'ties_boundaries': 'Ties and boundaries: >= vs >, the first / last item, and what happens when two values are equal.',
    'empty_groups': 'Empty input: an empty list, a group with no items, or a division by zero. Return what the task asks for in that case.',
    'hardcoding': 'Do not hardcode values (names, totals, positions) seen in the sample data.',
    'column_order': 'Right keys, wrong order. Expected order: {cols}. Build the dict / tuple in that order.',
    'columns': 'Check what you return ({detail}). Use the exact keys, or the exact shape (a number, a list, a dict) the task asks for.',
    'duplicates': 'Your result has duplicate items ({n_act} items, {n_exp} expected). An item may be added twice, or a set / an `if x not in ...` check is missing.',
    'extra_rows': 'Your result has more items than expected ({n_act} vs {n_exp}). A condition may be missing or too loose.',
    'no_rows': 'Your function returns an empty result. Check the conditions (== vs in, letter case, spaces) and that you append inside the loop.',
    'missing_rows': 'Your result has fewer items than expected ({n_act} vs {n_exp}). A condition may be too strict (> vs >=), or the loop stops early (break / return inside the loop).',
    'values_too': 'Some of the items you return also have different values.',
    'order': 'All items are correct but in the wrong order. Check sorted(..., key=..., reverse=...) and the tie-breaker.',
    'column_null_zero': '`{col}` is None where 0 is expected (or the opposite). Start counters and totals at 0.',
    'column_null': '`{col}` is None where a value is expected (or the opposite). Check that every path of your function returns a value.',
    'column_rounding': '`{col}` is off by a rounding difference. Use round(x, n) as the task asks, on the final result.',
    'column_sign': '`{col}` has the right size but the wrong sign: the subtraction is probably reversed.',
    'column_number': '`{col}` has different numbers. Re-check which items are included and the formula.',
    'column_text_format': '`{col}` differs only in letter case or spaces. Use .strip() / .lower() / .title() as the task asks.',
    'column_text': '`{col}` has different text values. Check the exact labels the task asks for.',
    'column_other': '`{col}` has a value of a different type than expected: a number vs text ("155" is not 155), or True/False vs text. Convert with int(), float() or str().',
    'values': 'Some values differ from the expected output. Compare your result with the example item by item.',
}
for _code, _text in _PYFUNC_MESSAGES.items():
    _MESSAGES[_code]["pyfunc"] = _text


# Git problems (decision 2026-12-01): one hint per repository check that differs, plus a git checklist
# for hidden tests. Codes git_<kind> receive {col} = the check column (e.g. log_main).
_GIT_MESSAGES: dict[str, str] = {
    "hidden_edge_cases": "Your commands pass Test cases 1-3 but fail the hidden check (a different starting repository). "
    "Make sure the commands do not depend on details of the public repositories, then check:",
    "nulls": "Commands that only work on one history: use the branch names given in the task, not commit hashes or messages copied from Test case 1.",
    "ties_boundaries": "Fast-forward vs merge commit: `git merge --no-ff` always creates a merge commit; plain `git merge` may fast-forward.",
    "empty_groups": "Nothing to commit: check `git status` before committing, and stage every file the task names.",
    "hardcoding": "Do not recreate the expected state by hand (new commits with the same messages): use the git command the task practises.",
}
GIT_CHECK_HINTS: dict[str, str] = {
    "head": "`{col}`: you end on a different branch. Check git switch / git checkout, and where the task wants you to finish.",
    "branches": "`{col}`: the list of branches differs. Create (git branch / git switch -c), rename (git branch -m) or delete (git branch -d) branches as asked.",
    "tags": "`{col}`: the tags differ. Check git tag <name> (and the commit it points to).",
    "status": "`{col}`: the working tree is not in the expected state. Check what is still modified, staged or untracked (git add, git commit, git restore, git rm --cached).",
    "stash": "`{col}`: the number of stash entries differs. Check git stash push / git stash pop / git stash drop.",
    "worktree": "`{col}`: files in the working folder differ (names or content). Check the file commands and conflict resolution.",
    "file": "`{col}`: this file has different content (or is missing). Re-check how you edited it or resolved its conflict.",
    "log": "`{col}`: the commits on this branch differ (messages, order, number). Check commit messages, and whether you merged, rebased, reset or reverted as asked.",
    "files": "`{col}`: the committed files differ. Check what you staged before each commit (git add) and what you removed.",
    "parents": "`{col}`: the type of the last commit differs: a merge commit has 2 parents. Check git merge --no-ff vs fast-forward or rebase.",
    "merged": "`{col}`: the set of branches merged into this one differs. Check which branch you merged and from where.",
    "remote": "`{col}`: origin does not have the expected commits on this branch. Check git push (and that you committed first).",
    "upstream": "`{col}`: the upstream (tracking branch) differs. Use git push -u origin <branch> or git branch --set-upstream-to.",
    "config": "`{col}`: this setting differs. Check git config <key> <value> (without --global).",
}
for _code, _text in _GIT_MESSAGES.items():
    _MESSAGES[_code]["git"] = _text
for _kind, _text in GIT_CHECK_HINTS.items():
    _MESSAGES[f"git_{_kind}"] = {"sql": _text, "git": _text}


def git_hints(actual: pd.DataFrame, expected: pd.DataFrame) -> list[Hint]:
    """One hint per git check column whose value differs (names only, safe; values stay in the tables)."""
    actual, expected = normalize_frame(actual), normalize_frame(expected)
    a_row = frame_rows(actual)[0] if len(actual) else ()
    e_row = frame_rows(expected)[0] if len(expected) else ()
    a_vals = dict(zip([str(c) for c in actual.columns], a_row, strict=False))
    hints: list[Hint] = []
    for col, exp in zip([str(c) for c in expected.columns], e_row, strict=False):
        if a_vals.get(col) == exp:
            continue
        kind = next((k for k in sorted(GIT_CHECK_HINTS, key=len, reverse=True) if col == k or col.startswith(f"{k}_")), "")
        if kind:
            hints.append(hint(f"git_{kind}", "git", col=col))
        if len(hints) >= MAX_HINTS:
            break
    return hints or [hint("values", "sql")]


def hint(code: str, problem_type: Lang = "sql", **params: object) -> Hint:
    variants = _MESSAGES[code]
    template = variants.get(problem_type, variants["sql"])
    str_params = {k: str(v) for k, v in params.items()}
    return Hint(code, template.format(**str_params), str_params)


def hidden_hints(problem_type: Lang = "sql") -> tuple[Hint, ...]:
    """Generic checklist when only hidden tests fail (no data involved)."""
    return tuple(
        hint(c, problem_type) for c in ("hidden_edge_cases", "nulls", "ties_boundaries", "empty_groups", "hardcoding")
    )


HIDDEN_HINTS: tuple[Hint, ...] = hidden_hints("sql")


def _clean_note(text: str) -> str | None:
    text = text.strip().replace("->", "→")
    return text[:1].upper() + text[1:] if text else None


def _json_note(code: str, key: str) -> str | None:
    """Excel wrong solutions are JSON answers with "bug" / "bug_vi" keys."""
    text = code.lstrip()
    if not text.startswith("{"):
        return None
    try:
        data = json.loads(text)
    except json.JSONDecodeError:
        return None
    value = data.get(key) if isinstance(data, dict) else None
    return _clean_note(value) if isinstance(value, str) else None


def bug_note(code: str) -> str | None:
    """The author's explanation from a wrong solution header (`-- Bug: ...` / `# Bug: ...` / JSON "bug")."""
    note = _json_note(code, "bug")
    if note:
        return note
    m = _BUG_RE.search(code)
    return _clean_note(m.group(1)) if m else None


def bug_note_vi(code: str) -> str | None:
    """Vietnamese version of the note (`-- Bug (vi): ...` / `# Bug (vi): ...` / JSON "bug_vi"), if any."""
    note = _json_note(code, "bug_vi")
    if note:
        return note
    m = _BUG_VI_RE.search(code)
    return _clean_note(m.group(1)) if m else None


def bug_note_from_file(path: Path) -> str | None:
    return bug_note(path.read_text(encoding="utf-8"))


def bug_note_vi_from_file(path: Path) -> str | None:
    return bug_note_vi(path.read_text(encoding="utf-8"))


def matches_output(actual: pd.DataFrame, mistake_output: pd.DataFrame, cfg: CheckerConfig) -> bool:
    """True when the learner's visible output equals a known wrong solution's visible output."""
    verdict, _ = compare_frames(actual, mistake_output, cfg, include_details=False)
    return verdict is Verdict.AC


def _sort_key(row: tuple[Cell, ...]) -> tuple[tuple[int, str], ...]:
    return tuple((0, "") if v is None else (1, f"{v}") for v in row)


def _is_num(v: Cell) -> bool:
    return isinstance(v, int | float) and not isinstance(v, bool)


def _is_rounding(a: float, e: float) -> bool:
    """A decimal lost, kept or cut (33 for 33.33, 33.3333 for 33.33), or a tiny drift from rounding too early.
    A gap such as 4.07 for 5.03 is another calculation, not rounding."""
    if math.isinf(a) or math.isinf(e) or math.isnan(a) or math.isnan(e):
        return False
    if a in (math.trunc(e), round(e)) and a != 0:
        return True
    gap = abs(a - e)
    return gap <= 0.0101 or (gap <= 0.05 and gap <= 0.02 * abs(e))


def _column_issue(a_vals: list[Cell], e_vals: list[Cell], tol: float) -> str | None:
    """Classify how one column differs (rows already aligned)."""
    kinds: Counter[str] = Counter()
    for a, e in zip(a_vals, e_vals, strict=True):
        if a == e or (_is_num(a) and _is_num(e) and math.isclose(float(a), float(e), rel_tol=tol, abs_tol=tol)):  # type: ignore[arg-type]
            continue
        if (a is None and e == 0) or (e is None and a == 0):
            kinds["null_zero"] += 1
        elif a is None or e is None:
            kinds["null"] += 1
        elif _is_num(a) and _is_num(e):
            fa, fe = float(a), float(e)  # type: ignore[arg-type]
            if _is_rounding(fa, fe):
                kinds["rounding"] += 1
            elif fe != 0 and math.isclose(fa, -fe):
                kinds["sign"] += 1
            else:
                kinds["number"] += 1
        elif isinstance(a, str) and isinstance(e, str):
            if " ".join(a.split()).lower() == " ".join(e.split()).lower():
                kinds["text_format"] += 1
            else:
                kinds["text"] += 1
        else:
            kinds["other"] += 1
    return kinds.most_common(1)[0][0] if kinds else None


def visible_hints(
    actual: pd.DataFrame, expected: pd.DataFrame, cfg: CheckerConfig, problem_type: Lang = "sql"
) -> list[Hint]:
    """Plain-language hints from the visible output vs the visible expected output (both public)."""
    if problem_type == "git":
        return git_hints(actual, expected)
    actual, expected = normalize_frame(actual), normalize_frame(expected)
    act_names = [normalize_column_name(c) for c in actual.columns]
    exp_names = [normalize_column_name(c) for c in expected.columns]
    h = lambda code, **kw: hint(code, problem_type, **kw)  # noqa: E731

    if len(act_names) != len(exp_names) or (cfg.check_column_names and act_names != exp_names):
        missing = [c for c in exp_names if c not in act_names]
        extra = [c for c in act_names if c not in exp_names]
        if cfg.check_column_names and not missing and not extra:
            return [h("column_order", cols=", ".join(exp_names))]
        parts = []
        if missing:
            parts.append(f"missing {', '.join(f'`{c}`' for c in missing)}")
        if extra:
            parts.append(f"unexpected {', '.join(f'`{c}`' for c in extra)}")
        detail = "; ".join(parts) or f"expected {len(exp_names)} columns, got {len(act_names)}"
        return [
            h(
                "columns",
                detail=detail,
                missing=", ".join(missing),
                extra=", ".join(extra),
                n_exp=len(exp_names),
                n_act=len(act_names),
            )
        ]

    act_rows, exp_rows = frame_rows(actual), frame_rows(expected)
    n_act, n_exp = len(act_rows), len(exp_rows)
    hints: list[Hint] = []
    if n_act != n_exp:
        if n_act > n_exp:
            if len(set(act_rows)) < n_act and len(set(act_rows)) <= n_exp:
                hints.append(h("duplicates", n_act=n_act, n_exp=n_exp))
            else:
                hints.append(h("extra_rows", n_act=n_act, n_exp=n_exp))
        elif n_act == 0:
            hints.append(h("no_rows"))
        else:
            hints.append(h("missing_rows", n_act=n_act, n_exp=n_exp))
        exp_set = Counter(exp_rows)
        overlap = sum((Counter(act_rows) & exp_set).values())
        if overlap and overlap < min(n_act, n_exp):
            hints.append(h("values_too"))
        return hints[:MAX_HINTS]

    if Counter(act_rows) == Counter(exp_rows) and cfg.order_matters:
        return [h("order")]

    a_sorted, e_sorted = align_rows(act_rows, exp_rows), exp_rows
    if a_sorted is act_rows and not cfg.order_matters:  # no key: compare the sorted rows
        a_sorted, e_sorted = sorted(act_rows, key=_sort_key), sorted(exp_rows, key=_sort_key)
    for c, name in enumerate([str(x) for x in expected.columns]):
        issue = _column_issue([r[c] for r in a_sorted], [r[c] for r in e_sorted], cfg.float_tolerance)
        if issue:
            hints.append(h(f"column_{issue}", col=name))
        if len(hints) >= MAX_HINTS:
            break
    if not hints:
        hints.append(h("values"))
    return hints
