# packages/grader/grader/runners/__init__.py
"""Execution layer (architecture §2.1): runs learner code inside the sandbox, or trusted author
solutions in-process from scripts. Runners never see expected output.

Runner modules import their heavy engines (psycopg, sqlglot) lazily, so importing this package
is cheap. Learner-caused failures are raised as the exceptions below; anything else is a bug
or an infrastructure problem (SE).
"""

from __future__ import annotations

MAX_OUTPUT_ROWS = 10_000  # architecture §7: more rows => RE output_too_large


class UserCodeError(Exception):
    """Base class for failures caused by the submitted code. `message` is learner-facing."""

    status = "re"

    def __init__(self, message: str) -> None:
        super().__init__(message)
        self.message = message


class UserCompileError(UserCodeError):
    """Parse error, guard violation, SyntaxError, transpile error => CE."""

    status = "ce"


class UserRuntimeError(UserCodeError):
    """Binder/runtime error, exception in solve(), wrong return type => RE."""

    status = "re"


class OutputTooLargeError(UserRuntimeError):
    """Result exceeds MAX_OUTPUT_ROWS (or the byte limit in the CLI) => RE output_too_large."""

    def __init__(self, message: str = "output_too_large") -> None:
        super().__init__(message)


class UserTimeoutError(UserCodeError):
    """In-process timeout (scripts / defense in depth). In the sandbox the worker enforces TLE."""

    status = "tle"


__all__ = [
    "MAX_OUTPUT_ROWS",
    "OutputTooLargeError",
    "UserCodeError",
    "UserCompileError",
    "UserRuntimeError",
    "UserTimeoutError",
]
