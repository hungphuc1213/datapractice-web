# packages/grader/grader/excel/__init__.py
"""Excel problems: template format (template.py) and Excel-specific judging (compare.py).

Execution: grader.runners.excel (Python) -> sandboxes/excel/run.mjs (Node + Univer).
"""

from grader.excel.compare import missing_functions, required_functions_explanation, used_functions
from grader.excel.template import ExcelTemplate, parse_formulas, parse_template, target_range, template_errors

__all__ = [
    "ExcelTemplate",
    "missing_functions",
    "parse_formulas",
    "parse_template",
    "required_functions_explanation",
    "target_range",
    "template_errors",
    "used_functions",
]
