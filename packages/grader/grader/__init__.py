# packages/grader/grader/__init__.py
"""Shared checker package for the practice platform (architecture §2.1).

Layers:
  - grader.runners.*  execution (sandbox, or in-process for trusted author solutions)
  - grader.compare    judging (worker / scripts only, where expected output exists)
  - grader.verdict    Verdict enum + aggregation

Heavy engines (psycopg, sqlglot, pyarrow) are imported lazily inside the functions that need them.
"""

from grader.compare import compare_frames
from grader.loader import (
    ProblemDir,
    ProblemLoadError,
    TopicDir,
    discover_problem_dirs,
    discover_topics,
    load_problem_dir,
    problem_version,
)
from grader.local import SolutionError, compute_expected, grade_local
from grader.spec import CheckerConfig, ProblemSpec, TestSpec, TopicSpec
from grader.verdict import AggregateResult, TestResult, Verdict, aggregate

__version__ = "0.2.0"

__all__ = [
    "AggregateResult",
    "CheckerConfig",
    "ProblemDir",
    "ProblemLoadError",
    "ProblemSpec",
    "SolutionError",
    "TestResult",
    "TestSpec",
    "TopicDir",
    "TopicSpec",
    "Verdict",
    "aggregate",
    "compare_frames",
    "compute_expected",
    "discover_problem_dirs",
    "discover_topics",
    "grade_local",
    "load_problem_dir",
    "problem_version",
]
