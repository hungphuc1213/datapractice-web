# packages/grader/grader/excel/__init__.py
"""Excel judging (Python side). Not implemented in the SQL MVP; see Open decision #4."""

from grader.excel.compare import check_required_functions, compare_cells

__all__ = ["check_required_functions", "compare_cells"]
