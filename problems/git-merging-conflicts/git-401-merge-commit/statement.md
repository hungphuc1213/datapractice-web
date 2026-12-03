# Merge with a Merge Commit

> Course: **Git for Data Analysts** · Topic: **Merging & Resolving Conflicts** · Difficulty: **easy** · Type: **Git commands**

## Context

Both `main` and `feature/kpi-cards` moved since they split. The team keeps feature work visible in history with a merge commit.

## Starting repository

`main` and `feature/kpi-cards` each have one commit the other does not have. You are on `main`. The two branches change different files.

## Requirements

- Merge `feature/kpi-cards` into `main` with the merge commit message `Merge KPI cards`.
- Keep the feature branch (do not delete it).
- Stay on `main`.

## Repository state that is checked

| Column | What is checked |
|---|---|
| `head` | current branch |
| `log_main` | commit messages on `main` (first parent, newest first) |
| `parents_main` | number of parents of the commit `main` points to (2 = merge commit) |
| `merged_main` | branches already contained in `main` |
| `files_main` | files committed in `main` with their content |

## Notes

- Write one command per line (no `;`, `&&` or pipes). Lines starting with `#` are comments.
- Graded on Test cases 1-2 (public: their starting repositories are under *Data → setup*) and on a hidden check that starts from a different repository: use git, do not copy values.
