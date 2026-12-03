# Resolve a Conflict: Keep Their Version

> Course: **Git for Data Analysts** · Topic: **Merging & Resolving Conflicts** · Difficulty: **medium** · Type: **Git commands**

## Context

Two people changed the alert threshold in `config.yml`. The data-quality team owns this setting, so their branch wins.

## Starting repository

`main` and `feature/alert-threshold` changed the same line of `config.yml`. You are on `main`.

## Requirements

- Merge `feature/alert-threshold` into `main`.
- Resolve the conflict in `config.yml` by keeping the version from `feature/alert-threshold`.
- Finish the merge with the commit message `Merge alert threshold`; the working tree must be clean.

## Repository state that is checked

| Column | What is checked |
|---|---|
| `log_main` | commit messages on `main` (first parent, newest first) |
| `parents_main` | number of parents of the commit `main` points to (2 = merge commit) |
| `file_config_yml` | content of `config.yml` in the working folder |
| `status` | `git status --porcelain` lines (`clean` when nothing is left) |

## Notes

- `git restore --theirs config.yml` is the newer spelling of `git checkout --theirs config.yml`.
- Write one command per line (no `;`, `&&` or pipes). Lines starting with `#` are comments.
- Graded on Test cases 1-2 (public: their starting repositories are under *Data → setup*) and on a hidden check that starts from a different repository: use git, do not copy values.
