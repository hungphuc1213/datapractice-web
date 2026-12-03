# packages/grader/grader/excel/compare.py
"""Excel judging, Python side (architecture §2.1, §7).

The answer table itself is compared like any SQL / Python result (`grader.compare.compare_frames`
on the frame built by `grader.runners.excel`). What is specific to Excel lives here:

  - used_functions(): function names called in a formula (string literals ignored)
  - missing_functions(): functions of `checker.required_functions` the answer never calls
  - required_functions_explanation(): learner reason `{code: "required_functions", params: {missing}}`

Function names are part of the public statement, so the reason is safe for hidden tests.
"""

from __future__ import annotations

import json
import re
from collections.abc import Iterable
from typing import Any

_STRING_RE = re.compile(r'"(?:[^"]|"")*"')
_SHEET_QUOTED_RE = re.compile(r"'(?:[^']|'')*'!")
_CALL_RE = re.compile(r"(?<![A-Za-z0-9_.!])([A-Za-z_][A-Za-z0-9_.]*)\s*\(")
_PREFIXES = ("_XLFN._XLWS.", "_XLFN.", "_XLWS.")


def canonical_function(name: str) -> str:
    """Upper-case name without Excel's `_xlfn.` storage prefixes."""
    upper = name.strip().upper()
    for prefix in _PREFIXES:
        if upper.startswith(prefix):
            return upper[len(prefix) :]
    return upper


def used_functions(formula: str) -> set[str]:
    """Function names called in one formula (`=SUMIFS(a, IF(b, 1, 0))` -> {"SUMIFS", "IF"})."""
    text = formula.strip()
    if not text.startswith("="):
        return set()
    text = _STRING_RE.sub('""', text)
    text = _SHEET_QUOTED_RE.sub("S!", text)
    return {canonical_function(m.group(1)) for m in _CALL_RE.finditer(text)}


def formulas_of(code: str) -> list[str]:
    """Formula texts of an answer `{"B2": "=..."}`; [] when the answer is not a JSON object."""
    try:
        data = json.loads(code) if code.strip() else {}
    except json.JSONDecodeError:
        return []
    if not isinstance(data, dict):
        return []
    return [v for k, v in data.items() if isinstance(v, str) and k not in ("bug", "bug_vi")]


def missing_functions(code: str, required: Iterable[str]) -> list[str]:
    """Required functions (canonical names, statement order) that no formula of the answer calls."""
    used: set[str] = set()
    for formula in formulas_of(code):
        used |= used_functions(formula)
    return [canonical_function(f) for f in required if canonical_function(f) not in used]


def required_functions_explanation(missing: list[str]) -> dict[str, Any]:
    """Learner-facing reason (grader.explain format) for a missing required function."""
    return {"code": "required_functions", "params": {"missing": list(missing)}}


__all__ = [
    "canonical_function",
    "formulas_of",
    "missing_functions",
    "required_functions_explanation",
    "used_functions",
]
