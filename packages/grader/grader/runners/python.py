# packages/grader/grader/runners/python.py
"""Python runner: harness for `solve(df) -> pd.DataFrame` (architecture §7).

  - exactly one input table (multi-table signature is Open decision #3 -> NotImplementedError)
  - SyntaxError or a banned import/builtin (static AST check) => CE
  - exception at import or inside solve(), missing solve, non-DataFrame result => RE
  - the DataFrame index is ignored; only columns are compared (call reset_index() to keep it)

The AST check is a convenience that gives a clear CE message; the real security boundary is the
sandbox (no network, read-only FS, non-root, resource limits).
"""

from __future__ import annotations

import ast
import signal
import threading
import traceback
from collections.abc import Iterator, Mapping
from contextlib import contextmanager
from pathlib import Path
from types import FrameType

import pandas as pd

from grader.io import load_table
from grader.normalize import normalize_frame
from grader.runners import (
    MAX_OUTPUT_ROWS,
    OutputTooLargeError,
    UserCompileError,
    UserRuntimeError,
    UserTimeoutError,
)
from grader.spec import validate_tables_schema

SOLVE_FUNCTION = "solve"

BANNED_MODULES: frozenset[str] = frozenset(
    {
        "os",
        "sys",
        "subprocess",
        "socket",
        "shutil",
        "pathlib",
        "ctypes",
        "importlib",
        "builtins",
        "multiprocessing",
        "threading",
        "signal",
        "pickle",
        "marshal",
        "http",
        "urllib",
        "requests",
        "ftplib",
        "smtplib",
        "asyncio",
        "pty",
        "resource",
    }
)
BANNED_CALLS: frozenset[str] = frozenset(
    {"__import__", "eval", "exec", "compile", "open", "input", "breakpoint", "globals", "vars"}
)


def check_python_source(code: str) -> ast.Module:
    """Parse learner code and reject banned imports/builtins. Raises UserCompileError."""
    try:
        tree = ast.parse(code, filename="solution.py")
    except SyntaxError as exc:
        where = f" (line {exc.lineno})" if exc.lineno else ""
        raise UserCompileError(f"SyntaxError{where}: {exc.msg}") from exc
    for node in ast.walk(tree):
        modules: list[str] = []
        if isinstance(node, ast.Import):
            modules = [alias.name for alias in node.names]
        elif isinstance(node, ast.ImportFrom):
            if node.level:
                raise UserCompileError("Relative imports are not allowed.")
            modules = [node.module or ""]
        for module in modules:
            if module.split(".")[0] in BANNED_MODULES:
                raise UserCompileError(f"Importing module '{module}' is not allowed in this problem.")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in BANNED_CALLS:
            raise UserCompileError(f"Calling {node.func.id}() is not allowed in this problem.")
        if isinstance(node, ast.Attribute) and node.attr.startswith("__") and node.attr.endswith("__"):
            raise UserCompileError(f"Accessing attribute '{node.attr}' is not allowed.")
    return tree


@contextmanager
def _time_limit(timeout_s: float | None) -> Iterator[None]:
    """SIGALRM-based limit (Unix main thread only); otherwise no in-process limit.

    In the sandbox the worker enforces the real wall-clock limit by killing the container.
    """
    usable = (
        timeout_s is not None
        and timeout_s > 0
        and hasattr(signal, "SIGALRM")
        and threading.current_thread() is threading.main_thread()
    )
    if not usable:
        yield
        return

    def _handler(signum: int, frame: FrameType | None) -> None:
        raise UserTimeoutError("Time limit exceeded.")

    previous = signal.signal(signal.SIGALRM, _handler)
    signal.setitimer(signal.ITIMER_REAL, float(timeout_s))  # type: ignore[arg-type]
    try:
        yield
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
        signal.signal(signal.SIGALRM, previous)


def _format_exception(exc: BaseException) -> str:
    """Last frame of the traceback inside the learner's file + the exception line."""
    frames = [f for f in traceback.extract_tb(exc.__traceback__) if f.filename == "solution.py"]
    location = f" (line {frames[-1].lineno})" if frames and frames[-1].lineno else ""
    return f"{type(exc).__name__}{location}: {exc}"


def run_solve(
    code: str,
    tables: Mapping[str, Mapping[str, str]],
    input_dir: Path,
    *,
    timeout_s: float | None = None,
    max_rows: int = MAX_OUTPUT_ROWS,
) -> pd.DataFrame:
    """Load the single input table, run `solve(df)` and return the normalized result."""
    schema = validate_tables_schema({k: dict(v) for k, v in tables.items()})
    if len(schema) != 1:
        raise NotImplementedError(
            "Python problems with more than one input table are not supported yet: the solve() "
            "signature for multiple tables is Open decision #3 in architecture.md."
        )
    ((table, columns),) = schema.items()
    df = load_table(Path(input_dir) / f"{table}.csv", columns)

    tree = check_python_source(code)
    compiled = compile(tree, "solution.py", "exec")
    namespace: dict[str, object] = {"__name__": "__solution__"}
    with _time_limit(timeout_s):
        try:
            exec(compiled, namespace)
        except UserTimeoutError:
            raise
        except (Exception, SystemExit) as exc:
            raise UserRuntimeError(_format_exception(exc)) from exc
        solve = namespace.get(SOLVE_FUNCTION)
        if not callable(solve):
            raise UserRuntimeError("Function solve(df) was not found.")
        try:
            result = solve(df.copy())
        except UserTimeoutError:
            raise
        except (Exception, SystemExit) as exc:
            raise UserRuntimeError(_format_exception(exc)) from exc

    if not isinstance(result, pd.DataFrame):
        raise UserRuntimeError(f"solve(df) must return a pandas.DataFrame, got {type(result).__name__}.")
    if len(result) > max_rows:
        raise OutputTooLargeError(f"output_too_large: the result has more than {max_rows} rows.")
    return normalize_frame(result.reset_index(drop=True))
