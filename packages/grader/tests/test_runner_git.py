# packages/grader/tests/test_runner_git.py
"""Git runner (grader/runners/git.py): setup repo, learner script, repository state as a one-row table."""

from __future__ import annotations

import csv
import shutil
from pathlib import Path

import pytest

from grader.diagnose import git_hints, visible_hints
from grader.runners import UserCompileError, UserRuntimeError
from grader.runners.git import parse_script, run_git
from grader.spec import CheckerConfig, GitSpec, ProblemSpec, git_check_column

pytestmark = pytest.mark.skipif(shutil.which("git") is None, reason="git is not installed")

TABLES = {"setup": {"step": "TEXT"}}
BASE_SETUP = [
    "git init -q -b main",
    "echo 'id,amount' > sales.csv",
    "git add sales.csv",
    "git commit -q -m 'Add sales data'",
    "git switch -q -c feature",
    "echo 'select 1;' > report.sql",
    "git add report.sql",
    "git commit -q -m 'Add revenue report'",
    "git switch -q main",
]


def write_setup(tmp_path: Path, steps: list[str], name: str = "data") -> Path:
    data = tmp_path / name
    data.mkdir()
    with (data / "setup.csv").open("w", encoding="utf-8", newline="") as fh:
        writer = csv.writer(fh)
        writer.writerow(["step"])
        for step in steps:
            writer.writerow([step])
    return data


def state(code: str, data: Path, checks: list[str]) -> dict[str, str]:
    frame = run_git(code, TABLES, data, GitSpec(checks=checks), timeout_s=20)
    assert len(frame) == 1
    return frame.iloc[0].to_dict()


def test_merge_no_ff_creates_a_merge_commit(tmp_path: Path) -> None:
    data = write_setup(tmp_path, BASE_SETUP)
    out = state(
        "git merge --no-ff feature -m 'Merge feature'\n",
        data,
        ["head", "branches", "log:main", "parents:main", "merged:main", "status"],
    )
    assert out == {
        "head": "main",
        "branches": "feature, main",
        "log_main": "Merge feature | Add sales data",
        "parents_main": "2",
        "merged_main": "feature, main",
        "status": "clean",
    }


def test_fast_forward_and_different_commands_give_the_same_state(tmp_path: Path) -> None:
    data = write_setup(tmp_path, BASE_SETUP)
    checks = ["head", "log:main", "parents:main", "files:main"]
    a = state("git merge feature", data, checks)
    b = state("# same result, other spelling\ngit checkout main\ngit merge --ff-only feature\n", data, checks)
    assert a == b
    assert a["log_main"] == "Add revenue report | Add sales data"
    assert a["parents_main"] == "1"
    assert a["files_main"] == "report.sql=select 1;; sales.csv=id,amount"


def test_new_commit_staging_and_worktree_checks(tmp_path: Path) -> None:
    data = write_setup(tmp_path, BASE_SETUP)
    code = """
    git switch -c fix-typo
    echo "id,amount,region" > sales.csv
    git add sales.csv
    git commit -m "Add region column"
    echo "draft" > notes.txt
    """
    out = state(code, data, ["head", "log:fix-typo", "status", "file:sales.csv", "file:missing.txt"])
    assert out["head"] == "fix-typo"
    assert out["log_fix_typo"] == "Add region column | Add sales data"
    assert out["status"] == "?? notes.txt"
    assert out["file_sales_csv"] == "id,amount,region"
    assert out["file_missing_txt"] == "(missing)"


def test_conflict_can_be_resolved_in_the_next_lines(tmp_path: Path) -> None:
    steps = [
        "git init -q -b main",
        "echo 'v1' > kpi.txt",
        "git add kpi.txt && git commit -q -m 'Init'",
        "git switch -q -c feature",
        "echo 'feature' > kpi.txt && git commit -q -am 'Feature change'",
        "git switch -q main",
        "echo 'main' > kpi.txt && git commit -q -am 'Main change'",
    ]
    data = write_setup(tmp_path, steps)
    code = "git merge feature\necho 'merged' > kpi.txt\ngit add kpi.txt\ngit commit -m 'Merge feature'\n"
    out = state(code, data, ["status", "file:kpi.txt", "parents:main", "log:main"])
    assert out == {
        "status": "clean",
        "file_kpi_txt": "merged",
        "parents_main": "2",
        "log_main": "Merge feature | Main change | Init",
    }


def test_push_to_origin_and_upstream(tmp_path: Path) -> None:
    steps = [*BASE_SETUP, "git init -q --bare ../remote.git", "git remote add origin ../remote.git", "git push -q origin main"]
    data = write_setup(tmp_path, steps)
    out = state("git push -u origin feature", data, ["remote:feature", "remote:main", "upstream:feature", "upstream:main"])
    assert out == {
        "remote_feature": "Add revenue report | Add sales data",
        "remote_main": "Add sales data",
        "upstream_feature": "origin/feature",
        "upstream_main": "(none)",
    }


def test_failing_git_command_is_a_runtime_error_with_the_line(tmp_path: Path) -> None:
    data = write_setup(tmp_path, BASE_SETUP)
    with pytest.raises(UserRuntimeError) as exc:
        run_git("git status\n\ngit switch feture\n", TABLES, data, GitSpec(checks=["head"]), timeout_s=20)
    assert exc.value.message.startswith("Line 3: `git switch feture` failed")


@pytest.mark.parametrize(
    "code, fragment",
    [
        ("git add . && git commit -m x", "`&&` is not supported"),
        ("git log | head", "`|` is not supported"),
        ("git add .; git commit -m x", "`;` is not supported"),
        ("python -c 'print(1)'", "`python` is not available"),
        ("cat a > b", "redirection is only supported"),
        ("git rebase -i HEAD~2", "interactive rebase"),
        ("git add -p", "interactive"),
        ("git commit -m 'unclosed", "No closing quotation"),
        ("# only a comment\n\n", "The script is empty"),
    ],
)
def test_shell_syntax_and_other_programs_are_compile_errors(code: str, fragment: str) -> None:
    with pytest.raises(UserCompileError) as exc:
        parse_script(code)
    assert fragment in exc.value.message


def test_paths_must_stay_inside_the_workspace(tmp_path: Path) -> None:
    data = write_setup(tmp_path, BASE_SETUP)
    with pytest.raises(UserRuntimeError) as exc:
        run_git("cat ../../../etc/passwd", TABLES, data, GitSpec(checks=["head"]), timeout_s=20)
    assert "outside the project folder" in exc.value.message
    with pytest.raises(UserRuntimeError) as exc:
        run_git("rm -rf .git", TABLES, data, GitSpec(checks=["head"]), timeout_s=20)
    assert "not allowed" in exc.value.message


def test_dollar_and_quotes_are_passed_literally(tmp_path: Path) -> None:
    data = write_setup(tmp_path, BASE_SETUP)
    out = state("git commit --allow-empty -m \"Costs $(whoami) and $5\"", data, ["log:main"])
    assert out["log_main"] == "Costs $(whoami) and $5 | Add sales data"


def test_without_repository_every_check_says_no_repo(tmp_path: Path) -> None:
    data = write_setup(tmp_path, ["echo hello > a.txt"])
    out = state("ls", data, ["head", "log:main"])
    assert out == {"head": "(no repo)", "log_main": "(no repo)"}


def test_check_column_names_and_spec_validation() -> None:
    assert git_check_column("log:main") == "log_main"
    assert git_check_column("file:README.md") == "file_readme_md"
    assert git_check_column("parents:HEAD~1") == "parents_head_1"
    with pytest.raises(ValueError):
        GitSpec(checks=["rm -rf /"])
    with pytest.raises(ValueError):
        GitSpec(checks=["log:main", "log:main"])
    base = {
        "slug": "git-101-first-commit",
        "title": "First commit",
        "type": "git",
        "difficulty": "easy",
        "tables": TABLES,
        "checker": {"order_matters": True, "git": {"checks": ["head", "log:main"]}},
        "tests": [{"id": "visible", "hidden": False}],
    }
    spec = ProblemSpec.model_validate(base)  # hidden tests are optional for git
    assert spec.checker.git is not None
    with pytest.raises(ValueError, match="setup"):
        ProblemSpec.model_validate({**base, "tables": {"setup": {"step": "TEXT"}, "x": {"a": "TEXT"}}})
    with pytest.raises(ValueError, match="checker.git"):
        ProblemSpec.model_validate({**base, "checker": {"order_matters": True}})
    with pytest.raises(ValueError, match="order_matters"):
        ProblemSpec.model_validate({**base, "checker": {"git": {"checks": ["head"]}}})


def test_git_hints_name_the_differing_checks(tmp_path: Path) -> None:
    data = write_setup(tmp_path, BASE_SETUP)
    checks = ["head", "log:main", "parents:main"]
    expected = run_git("git merge --no-ff feature -m 'Merge feature'", TABLES, data, GitSpec(checks=checks), timeout_s=20)
    actual = run_git("git merge feature", TABLES, data, GitSpec(checks=checks), timeout_s=20)
    hints = git_hints(actual, expected)
    assert [h.code for h in hints] == ["git_log", "git_parents"]
    assert hints[0].params == {"col": "log_main"}
    cfg = CheckerConfig(order_matters=True, git=GitSpec(checks=checks))
    assert [h.code for h in visible_hints(actual, expected, cfg, "git")] == ["git_log", "git_parents"]
