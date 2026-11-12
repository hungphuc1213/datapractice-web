# packages/grader/grader/excel/compare.py
"""Excel checker, Python side (architecture §2.1, §7). STUB.

Execution happens in Node (`sandboxes/excel/run.mjs`, HyperFormula) and produces
`result.json` with the values of `checker.target_cells`. Judging will live here:

  - compare_cells(): compare actual vs expected target-cell values with the same numeric /
    NULL rules as `grader.compare` (float_tolerance, null_equals_zero).
  - check_required_functions(): verify each formula's AST uses the functions listed in
    `checker.required_functions` (e.g. VLOOKUP, SUMIFS); an unparsable formula => CE.

Both are blocked on Open decision #4 (format of template.json, how test data is placed in the
sheet, solution_formulas.json, target_cells). Until then they raise NotImplementedError so no
Excel problem can be graded by accident.
"""

from __future__ import annotations

from collections.abc import Mapping
from typing import Any

from grader.spec import CheckerConfig
from grader.verdict import Verdict

_MESSAGE = (
    "Excel checker is not implemented yet: the Excel problem format is Open decision #4 in "
    "architecture.md (template.json, data placement, solution_formulas.json, target_cells)."
)


def compare_cells(
    actual: Mapping[str, Any],
    expected: Mapping[str, Any],
    cfg: CheckerConfig,
    *,
    include_details: bool = False,
) -> tuple[Verdict, str]:
    """Compare `{cell_ref: value}` maps for `cfg.target_cells`. Not implemented yet."""
    raise NotImplementedError(_MESSAGE)


def check_required_functions(formulas: Mapping[str, str], required: list[str]) -> tuple[Verdict, str]:
    """Check that the learner's formulas use every function in `required`. Not implemented yet."""
    raise NotImplementedError(_MESSAGE)
