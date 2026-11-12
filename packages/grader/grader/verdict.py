# packages/grader/grader/verdict.py
"""Verdict enum, per-test result and the submission-level aggregation rule (architecture §4.3)."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field
from enum import StrEnum
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    import pandas as pd


class Verdict(StrEnum):
    """Shared verdict values. API and TypeScript use the same string values."""

    AC = "AC"  # accepted
    WA = "WA"  # wrong answer
    RE = "RE"  # runtime error (incl. output_too_large)
    TLE = "TLE"  # time limit exceeded
    MLE = "MLE"  # memory limit exceeded (container OOMKilled)
    CE = "CE"  # compile error (parse / guard / SyntaxError)
    SE = "SE"  # system error (infrastructure, never the learner's fault)


@dataclass
class TestResult:
    """Result of running one test.

    `reason` is internal (worker logs / scripts) and must never be sent to the frontend for a
    hidden test. `error` is the learner-facing CE/RE message; only expose it for visible tests.
    `output` is the learner's normalized output; grade_local only fills it for visible tests.
    """

    __test__ = False  # keep pytest from collecting this class

    test_id: str
    hidden: bool
    weight: float
    verdict: Verdict
    runtime_ms: int | None = None
    reason: str = ""
    error: str | None = None
    output: pd.DataFrame | None = field(default=None, repr=False, compare=False)


@dataclass(frozen=True)
class AggregateResult:
    """Submission-level verdict and score."""

    verdict: Verdict
    score: float
    tests: tuple[TestResult, ...]


def aggregate(results: Sequence[TestResult]) -> AggregateResult:
    """Combine per-test results, in yaml order, into one verdict and a score.

    Rule (architecture §4.3):
      1. any SE  -> SE
      2. any CE  -> CE
      3. all AC  -> AC
      4. otherwise the verdict of the first non-AC test, in order.
    score = 100 * sum(weight of AC tests) / sum(weight), rounded to 2 decimals.
    """
    if not results:
        raise ValueError("aggregate() needs at least one test result")

    verdicts = [r.verdict for r in results]
    if Verdict.SE in verdicts:
        overall = Verdict.SE
    elif Verdict.CE in verdicts:
        overall = Verdict.CE
    elif all(v is Verdict.AC for v in verdicts):
        overall = Verdict.AC
    else:
        overall = next(v for v in verdicts if v is not Verdict.AC)

    total_weight = sum(r.weight for r in results)
    if total_weight <= 0:
        raise ValueError("sum of test weights must be > 0")
    ac_weight = sum(r.weight for r in results if r.verdict is Verdict.AC)
    score = round(100.0 * ac_weight / total_weight, 2)
    return AggregateResult(verdict=overall, score=score, tests=tuple(results))
