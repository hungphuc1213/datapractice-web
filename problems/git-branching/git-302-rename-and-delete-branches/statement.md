# Rename and Clean Up Branches

> Course: **Git for Data Analysts** · Topic: **Working with Branches** · Difficulty: **medium** · Type: **Git commands**

## Context

The team adopted a naming convention (`fix/...`, `feature/...`). Your repository still has an old branch name and a branch that was already merged.

## Starting repository

Branches: `main` (checked out), `fix-typo` (one unmerged commit) and `old-experiment` (already merged into `main`).

## Requirements

- Rename `fix-typo` to `fix/dashboard-typo` (its commit must be kept).
- Delete `old-experiment` with the safe delete option.
- Stay on `main`.

## Repository state that is checked

| Column | What is checked |
|---|---|
| `head` | current branch |
| `branches` | local branches |
| `log_fix_dashboard_typo` | commit messages on `fix/dashboard-typo` (first parent, newest first) |

## Notes

- Write one command per line (no `;`, `&&` or pipes). Lines starting with `#` are comments.
- Graded on Test cases 1-2 (public: their starting repositories are under *Data → setup*) and on a hidden check that starts from a different repository: use git, do not copy values.
