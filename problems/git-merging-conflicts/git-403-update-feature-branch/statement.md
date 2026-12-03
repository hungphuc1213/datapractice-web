# Update a Feature Branch from main

> Course: **Git for Data Analysts** · Topic: **Merging & Resolving Conflicts** · Difficulty: **medium** · Type: **Git commands**

## Context

Your branch `feature/new-metrics` is behind `main`. Before opening a pull request you bring `main` into your branch; in the conflict, your new definition must win.

## Starting repository

You are on `feature/new-metrics`. `main` has two newer commits; one of them changed the same line of `metrics.yml` as your branch.

## Requirements

- Merge `main` into `feature/new-metrics` (stay on the feature branch).
- Resolve the conflict in `metrics.yml` by keeping your branch's version.
- Finish with the commit message `Merge main into feature/new-metrics`; the working tree must be clean.

## Repository state that is checked

| Column | What is checked |
|---|---|
| `head` | current branch |
| `log_feature_new_metrics` | commit messages on `feature/new-metrics` (first parent, newest first) |
| `parents_feature_new_metrics` | number of parents of the commit `feature/new-metrics` points to (2 = merge commit) |
| `file_metrics_yml` | content of `metrics.yml` in the working folder |
| `files_feature_new_metrics` | files committed in `feature/new-metrics` with their content |
| `status` | `git status --porcelain` lines (`clean` when nothing is left) |

## Notes

- Write one command per line (no `;`, `&&` or pipes). Lines starting with `#` are comments.
- Graded on Test cases 1-2 (public: their starting repositories are under *Data → setup*) and on a hidden check that starts from a different repository: use git, do not copy values.
