# packages/grader/grader/runners/git.py
"""Git runner (decision 2026-12-01): learner git commands -> repository state -> one-row table.

  1. a fresh workspace with `repo/` (cwd) is built by the trusted `setup` table of the test
     (one shell step per row, run in order with bash: git init, echo > file, git commit ...)
  2. the learner script runs line by line (`git ...` plus a few file commands implemented here:
     echo [> | >>], cat, ls, touch, mkdir, rm, mv, cp, cd, pwd). No shell: no pipes, `;`, `&&`,
     substitutions or redirections other than `echo ... > file`. Paths must stay inside the workspace.
     A failing git command is RE ("Line n: ...") except a merge / rebase / cherry-pick / revert /
     stash pop / pull that stops on a conflict: resolving it is often the exercise.
  3. the state named by `checker.git.checks` is read back with git plumbing; each check becomes one
     column (log:main -> log_main) holding a canonical text value. Commit hashes and dates never
     appear, so the same history built by different commands compares equal.

Checks:
  head            current branch, "(detached)" or "(no repo)"
  branches        local branches, sorted, ", " separated
  tags            tags, sorted
  status          `git status --porcelain` lines, sorted, "; " separated, "clean" when empty
  stash           number of stash entries
  worktree        files of the work tree (no .git) as "path=content", sorted, "; " separated
  log:<ref>       first-parent commit subjects from <ref>, newest first, " | " separated
  files:<ref>     files committed in <ref> as "path=content"
  parents:<ref>   number of parents of the commit <ref> points to (2 = merge commit)
  merged:<ref>    local branches whose tip is contained in <ref>, sorted
  remote:<branch> first-parent subjects of <branch> in the `origin` repository (after a push)
  upstream:<br>   upstream of local branch <br> ("origin/main") or "(none)"
  file:<path>     content of one work-tree file, "(missing)" when absent
  config:<key>    `git config --get <key>` in the repository, "(unset)" when absent
Missing refs read "(missing)". File contents: CRLF -> LF, trailing blanks stripped, newlines shown as "\\n".
"""

from __future__ import annotations

import os
import shlex
import shutil
import subprocess
import tempfile
import time
from collections.abc import Mapping, Sequence
from pathlib import Path
from typing import Any

import pandas as pd

from grader.io import read_csv_rows
from grader.runners import UserCompileError, UserRuntimeError, UserTimeoutError
from grader.spec import GitSpec, git_check_column, validate_tables_schema

SETUP_TABLE = "setup"
MAX_LINES = 200
MAX_CONTENT_CHARS = 300
FILE_COMMANDS = frozenset({"echo", "cat", "ls", "touch", "mkdir", "rm", "mv", "cp", "cd", "pwd"})
ALLOWED_COMMANDS = FILE_COMMANDS | {"git"}
# A git command that stops on a conflict exits 1; the learner then resolves it (not an error).
CONFLICT_SUBCOMMANDS = frozenset({"merge", "rebase", "cherry-pick", "revert", "stash", "pull", "am"})
INTERACTIVE = {
    ("rebase", "-i"): "interactive rebase (git rebase -i) is not available here: use a non-interactive command",
    ("rebase", "--interactive"): "interactive rebase is not available here: use a non-interactive command",
    ("add", "-p"): "git add -p is interactive: add whole files instead",
    ("add", "--patch"): "git add --patch is interactive: add whole files instead",
    ("add", "-i"): "git add -i is interactive: add whole files instead",
}
_FORBIDDEN_TOKENS = {";", "&", "&&", "|", "||", "<", "<<", "(", ")", "`"}
_BASE_EPOCH = 1_767_225_600  # 2026-01-01T00:00:00Z: commit dates advance one minute per command


class GitSetupError(RuntimeError):
    """A setup step of the test failed (problem authoring / infrastructure error, never the learner)."""


def _clock(step: int) -> str:
    return f"{_BASE_EPOCH + 60 * step} +0700"


def git_env(home: Path, step: int) -> dict[str, str]:
    """Deterministic, non-interactive git: fixed identity and dates, no pager, no editor, no system config."""
    env = {
        "PATH": os.environ.get("PATH", "/usr/local/bin:/usr/bin:/bin"),
        "HOME": str(home),
        "LANG": "C.UTF-8",
        "LC_ALL": "C.UTF-8",
        "GIT_CONFIG_NOSYSTEM": "1",
        "GIT_CONFIG_GLOBAL": str(home / ".gitconfig"),
        "GIT_TERMINAL_PROMPT": "0",
        "GIT_EDITOR": "true",
        "GIT_SEQUENCE_EDITOR": "true",
        "GIT_MERGE_AUTOEDIT": "no",
        "GIT_PAGER": "cat",
        "PAGER": "cat",
        "GIT_AUTHOR_NAME": "Learner",
        "GIT_AUTHOR_EMAIL": "learner@lydata.local",
        "GIT_COMMITTER_NAME": "Learner",
        "GIT_COMMITTER_EMAIL": "learner@lydata.local",
        "GIT_AUTHOR_DATE": _clock(step),
        "GIT_COMMITTER_DATE": _clock(step),
    }
    return env


def _write_global_config(home: Path) -> None:
    (home / ".gitconfig").write_text(
        "[init]\n\tdefaultBranch = main\n[advice]\n\tdetachedHead = false\n[core]\n\tautocrlf = false\n"
        "[pull]\n\trebase = false\n[merge]\n\tconflictStyle = merge\n[color]\n\tui = false\n",
        encoding="utf-8",
    )


# ------------------------------------------------------------------ parsing the learner script


def script_lines(code: str) -> list[tuple[int, str]]:
    """(line number, text) of the commands; blank lines and `#` comments are skipped."""
    out = []
    for n, raw in enumerate(code.replace("\r\n", "\n").split("\n"), 1):
        text = raw.strip()
        if text and not text.startswith("#"):
            out.append((n, text))
    return out


def tokenize(line: str, n: int) -> list[str]:
    """Split one command like a shell would (quotes), rejecting shell control syntax (CE)."""
    lexer = shlex.shlex(line, posix=True, punctuation_chars=";&|<>()`")
    lexer.whitespace_split = True
    lexer.commenters = ""
    try:
        tokens = list(lexer)
    except ValueError as exc:  # unbalanced quotes
        raise UserCompileError(f"Line {n}: {exc} in `{line}`") from exc
    bad = [t for t in tokens if t in _FORBIDDEN_TOKENS]
    if bad:
        raise UserCompileError(
            f"Line {n}: `{bad[0]}` is not supported. Write one command per line (no pipes, `;` or `&&`)."
        )
    if not tokens:
        raise UserCompileError(f"Line {n}: empty command")
    if tokens[0] not in ALLOWED_COMMANDS:
        raise UserCompileError(
            f"Line {n}: `{tokens[0]}` is not available. Use git commands (and echo, cat, ls, touch, mkdir, rm, mv, cp, cd)."
        )
    redirects = [i for i, t in enumerate(tokens) if t in (">", ">>")]
    if redirects and (tokens[0] != "echo" or len(redirects) > 1 or redirects[0] != len(tokens) - 2):
        raise UserCompileError(f"Line {n}: redirection is only supported as `echo text > file` or `echo text >> file`.")
    if tokens[0] == "git":
        args = tokens[1:]
        sub = next((a for a in args if not a.startswith("-")), "")
        for (cmd, flag), message in INTERACTIVE.items():
            if sub == cmd and flag in args:
                raise UserCompileError(f"Line {n}: {message}.")
    return tokens


def parse_script(code: str) -> list[tuple[int, str, list[str]]]:
    lines = script_lines(code)
    if not lines:
        raise UserCompileError("The script is empty: write at least one git command.")
    if len(lines) > MAX_LINES:
        raise UserCompileError(f"Too many commands ({len(lines)}); the limit is {MAX_LINES}.")
    return [(n, text, tokenize(text, n)) for n, text in lines]


# ------------------------------------------------------------------ executing


class _Session:
    """One workspace: setup, learner commands, state inspection."""

    def __init__(self, root: Path, deadline: float) -> None:
        self.root = root.resolve()
        self.home = self.root / ".home"
        self.home.mkdir()
        _write_global_config(self.home)
        self.repo = self.root / "repo"
        self.repo.mkdir()
        self.cwd = self.repo
        self.deadline = deadline
        self.step = 0

    # -- helpers
    def _remaining(self) -> float:
        left = self.deadline - time.monotonic()
        if left <= 0:
            raise UserTimeoutError("time limit exceeded")
        return left

    def _path(self, arg: str, n: int) -> Path:
        path = (self.cwd / arg).resolve() if not os.path.isabs(arg) else Path(arg).resolve()
        if path != self.root and self.root not in path.parents:
            raise UserRuntimeError(f"Line {n}: path `{arg}` is outside the project folder.")
        if self.home == path or self.home in path.parents:
            raise UserRuntimeError(f"Line {n}: path `{arg}` is not available.")
        return path

    def git(self, args: Sequence[str], cwd: Path | None = None, check: bool = False) -> subprocess.CompletedProcess[str]:
        self.step += 1
        try:
            proc = subprocess.run(
                ["git", *args],
                cwd=cwd or self.repo,
                env=git_env(self.home, self.step),
                capture_output=True,
                text=True,
                timeout=self._remaining(),
                stdin=subprocess.DEVNULL,
            )
        except subprocess.TimeoutExpired as exc:
            raise UserTimeoutError("time limit exceeded") from exc
        if check and proc.returncode != 0:
            raise RuntimeError(f"git {' '.join(args)} failed: {proc.stderr.strip()}")
        return proc

    # -- setup (trusted author steps, real bash)
    def setup(self, steps: Sequence[str]) -> None:
        for i, step in enumerate(steps, 1):
            self.step += 1
            try:
                proc = subprocess.run(
                    ["bash", "-c", step],
                    cwd=self.repo,
                    env=git_env(self.home, self.step),
                    capture_output=True,
                    text=True,
                    timeout=self._remaining(),
                    stdin=subprocess.DEVNULL,
                )
            except subprocess.TimeoutExpired as exc:
                raise GitSetupError(f"setup step {i} timed out: {step}") from exc
            if proc.returncode != 0:
                raise GitSetupError(f"setup step {i} failed ({proc.returncode}): {step}\n{proc.stderr.strip()}")

    # -- learner commands
    def run_line(self, n: int, line: str, tokens: list[str]) -> None:
        self._remaining()
        cmd, args = tokens[0], tokens[1:]
        if cmd == "git":
            proc = self.git(args, cwd=self.cwd)
            if proc.returncode != 0:
                output = (proc.stdout + proc.stderr).strip()
                sub = next((a for a in args if not a.startswith("-")), "")
                if sub in CONFLICT_SUBCOMMANDS and "CONFLICT" in output:
                    return  # stopped on a conflict: the next lines may resolve it
                tail = "\n".join(output.splitlines()[-6:]) or f"exit code {proc.returncode}"
                raise UserRuntimeError(f"Line {n}: `{line}` failed:\n{tail}")
            return
        getattr(self, f"_cmd_{cmd}")(n, line, args)

    def _cmd_echo(self, n: int, line: str, args: list[str]) -> None:
        newline = True
        if args and args[0] == "-n":
            newline, args = False, args[1:]
        target = None
        mode = "w"
        if len(args) >= 2 and args[-2] in (">", ">>"):
            mode = "a" if args[-2] == ">>" else "w"
            target, args = args[-1], args[:-2]
        if target is None:
            return  # echo to the console: nothing to keep
        path = self._path(target, n)
        if path.is_dir():
            raise UserRuntimeError(f"Line {n}: `{target}` is a folder.")
        if not path.parent.is_dir():
            raise UserRuntimeError(f"Line {n}: folder of `{target}` does not exist (create it with mkdir).")
        with path.open(mode, encoding="utf-8", newline="\n") as fh:
            fh.write(" ".join(args) + ("\n" if newline else ""))

    def _cmd_cat(self, n: int, line: str, args: list[str]) -> None:
        for a in args:
            if not self._path(a, n).is_file():
                raise UserRuntimeError(f"Line {n}: `{a}`: no such file.")

    def _cmd_ls(self, n: int, line: str, args: list[str]) -> None:
        for a in [x for x in args if not x.startswith("-")]:
            if not self._path(a, n).exists():
                raise UserRuntimeError(f"Line {n}: `{a}`: no such file or folder.")

    def _cmd_pwd(self, n: int, line: str, args: list[str]) -> None:
        return

    def _cmd_touch(self, n: int, line: str, args: list[str]) -> None:
        if not args:
            raise UserRuntimeError(f"Line {n}: touch needs a file name.")
        for a in args:
            path = self._path(a, n)
            if not path.parent.is_dir():
                raise UserRuntimeError(f"Line {n}: folder of `{a}` does not exist.")
            path.touch()

    def _cmd_mkdir(self, n: int, line: str, args: list[str]) -> None:
        parents = "-p" in args
        names = [a for a in args if a != "-p"]
        if not names:
            raise UserRuntimeError(f"Line {n}: mkdir needs a folder name.")
        for a in names:
            path = self._path(a, n)
            if path.exists() and not parents:
                raise UserRuntimeError(f"Line {n}: `{a}` already exists.")
            try:
                path.mkdir(parents=parents, exist_ok=parents)
            except FileNotFoundError as exc:
                raise UserRuntimeError(f"Line {n}: parent folder of `{a}` does not exist (use mkdir -p).") from exc

    def _cmd_rm(self, n: int, line: str, args: list[str]) -> None:
        flags = "".join(a[1:] for a in args if a.startswith("-"))
        names = [a for a in args if not a.startswith("-")]
        if not names:
            raise UserRuntimeError(f"Line {n}: rm needs a file name.")
        for a in names:
            path = self._path(a, n)
            if path in (self.root, self.repo) or path.name == ".git" or (self.repo / ".git") in path.parents:
                raise UserRuntimeError(f"Line {n}: removing `{a}` is not allowed.")
            if path.is_dir():
                if "r" not in flags and "R" not in flags:
                    raise UserRuntimeError(f"Line {n}: `{a}` is a folder (use rm -r).")
                shutil.rmtree(path)
            elif path.exists():
                path.unlink()
            elif "f" not in flags:
                raise UserRuntimeError(f"Line {n}: `{a}`: no such file.")

    def _cmd_mv(self, n: int, line: str, args: list[str]) -> None:
        names = [a for a in args if not a.startswith("-")]
        if len(names) != 2:
            raise UserRuntimeError(f"Line {n}: use `mv <source> <target>`.")
        src, dst = self._path(names[0], n), self._path(names[1], n)
        if not src.exists():
            raise UserRuntimeError(f"Line {n}: `{names[0]}`: no such file.")
        shutil.move(str(src), str(dst / src.name if dst.is_dir() else dst))

    def _cmd_cp(self, n: int, line: str, args: list[str]) -> None:
        recursive = any(a in ("-r", "-R") for a in args)
        names = [a for a in args if not a.startswith("-")]
        if len(names) != 2:
            raise UserRuntimeError(f"Line {n}: use `cp <source> <target>`.")
        src, dst = self._path(names[0], n), self._path(names[1], n)
        if not src.exists():
            raise UserRuntimeError(f"Line {n}: `{names[0]}`: no such file.")
        target = dst / src.name if dst.is_dir() else dst
        if src.is_dir():
            if not recursive:
                raise UserRuntimeError(f"Line {n}: `{names[0]}` is a folder (use cp -r).")
            shutil.copytree(src, target)
        else:
            shutil.copy2(src, target)

    def _cmd_cd(self, n: int, line: str, args: list[str]) -> None:
        target = self._path(args[0] if args else str(self.repo), n)
        if not target.is_dir():
            raise UserRuntimeError(f"Line {n}: `{args[0] if args else ''}`: no such folder.")
        self.cwd = target

    # -- state
    def _out(self, args: Sequence[str], cwd: Path | None = None) -> str | None:
        proc = self.git(args, cwd=cwd)
        return proc.stdout if proc.returncode == 0 else None

    def _has_repo(self) -> bool:
        return (self.repo / ".git").exists()

    def _ref_ok(self, ref: str, cwd: Path | None = None) -> bool:
        return self._out(["rev-parse", "--verify", "--quiet", f"{ref}^{{commit}}"], cwd) is not None

    def _content(self, text: str) -> str:
        text = text.replace("\r\n", "\n")
        lines = [ln.rstrip() for ln in text.split("\n")]
        while lines and not lines[-1]:
            lines.pop()
        value = "\\n".join(lines)
        return value if len(value) <= MAX_CONTENT_CHARS else value[:MAX_CONTENT_CHARS] + "…"

    def _list(self, items: Sequence[str], sep: str = ", ", empty: str = "(none)") -> str:
        items = [i for i in items if i]
        return sep.join(items) if items else empty

    def check(self, name: str) -> str:
        if not self._has_repo():
            return "(no repo)"
        kind, _, arg = name.partition(":")
        if kind == "head":
            out = self._out(["symbolic-ref", "--short", "-q", "HEAD"])
            return out.strip() if out else "(detached)"
        if kind == "branches":
            out = self._out(["for-each-ref", "--format=%(refname:short)", "refs/heads"]) or ""
            return self._list(sorted(out.split()))
        if kind == "tags":
            out = self._out(["tag", "--list"]) or ""
            return self._list(sorted(out.split()))
        if kind == "status":
            out = self._out(["status", "--porcelain=v1", "--untracked-files=all"]) or ""
            return self._list(sorted(ln.rstrip() for ln in out.splitlines()), "; ", "clean")
        if kind == "stash":
            out = self._out(["stash", "list"]) or ""
            return str(len([ln for ln in out.splitlines() if ln.strip()]))
        if kind == "worktree":
            files = sorted(
                p.relative_to(self.repo).as_posix()
                for p in self.repo.rglob("*")
                if p.is_file() and ".git" not in p.relative_to(self.repo).parts
            )
            return self._list(
                [f"{f}={self._content((self.repo / f).read_text(encoding='utf-8', errors='replace'))}" for f in files],
                "; ",
            )
        if kind == "file":
            path = self.repo / arg
            return self._content(path.read_text(encoding="utf-8", errors="replace")) if path.is_file() else "(missing)"
        if kind == "config":
            out = self._out(["config", "--local", "--get", arg])
            return out.strip() if out else "(unset)"
        if kind == "upstream":
            out = self._out(["rev-parse", "--abbrev-ref", "--symbolic-full-name", f"{arg}@{{upstream}}"])
            return out.strip() if out else "(none)"
        if kind == "remote":
            url = self._out(["remote", "get-url", "origin"])
            if not url:
                return "(no remote)"
            remote = (self.repo / url.strip()).resolve()
            if not (remote.is_dir() and (self.root == remote or self.root in remote.parents)):
                return "(no remote)"
            if not self._ref_ok(f"refs/heads/{arg}", remote):
                return "(missing)"
            out = self._out(["log", "--first-parent", "--format=%s", f"refs/heads/{arg}"], remote) or ""
            return self._list(out.splitlines(), " | ")
        # ref-based checks
        if not self._ref_ok(arg):
            return "(missing)"
        if kind == "log":
            out = self._out(["log", "--first-parent", "--format=%s", arg]) or ""
            return self._list(out.splitlines(), " | ")
        if kind == "parents":
            out = self._out(["rev-list", "--parents", "-n", "1", arg]) or ""
            return str(max(len(out.split()) - 1, 0))
        if kind == "merged":
            out = self._out(["branch", "--merged", arg, "--format=%(refname:short)"]) or ""
            return self._list(sorted(out.split()))
        if kind == "files":
            out = self._out(["ls-tree", "-r", "--name-only", arg]) or ""
            parts = []
            for f in sorted(out.splitlines()):
                blob = self._out(["show", f"{arg}:{f}"]) or ""
                parts.append(f"{f}={self._content(blob)}")
            return self._list(parts, "; ")
        raise ValueError(f"unknown git check {name!r}")  # spec validation prevents this


def read_setup(data_dir: Path, tables: Mapping[str, Mapping[str, str]]) -> list[str]:
    schema = validate_tables_schema(dict(tables))
    rows = read_csv_rows(data_dir / f"{SETUP_TABLE}.csv", schema[SETUP_TABLE])
    return [r[0] for r in rows if r[0]]


def run_git(
    code: str,
    tables: Mapping[str, Mapping[str, str]],
    data_dir: Path,
    git: GitSpec | Mapping[str, Any],
    *,
    max_rows: int | None = None,
    timeout_s: float | None = None,
) -> pd.DataFrame:
    """Run the learner script on the test's starting repository; return the state as a one-row table."""
    spec = git if isinstance(git, GitSpec) else GitSpec.model_validate(git)
    commands = parse_script(code)  # CE before any work
    steps = read_setup(Path(data_dir), tables)
    deadline = time.monotonic() + (timeout_s or 10.0)
    with tempfile.TemporaryDirectory(prefix="gitjob-") as tmp:
        session = _Session(Path(tmp), deadline)
        session.setup(steps)
        session.deadline = time.monotonic() + (timeout_s or 10.0)  # setup time is not the learner's
        for n, line, tokens in commands:
            session.run_line(n, line, tokens)
        row = {git_check_column(c): session.check(c) for c in spec.checks}
    return pd.DataFrame([row], columns=list(row), dtype="object")
