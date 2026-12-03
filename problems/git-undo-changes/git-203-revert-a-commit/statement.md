# Revert a Shared Commit

> Course: **Git for Data Analysts** · Topic: **Undoing Changes: restore, reset, revert & amend** · Difficulty: **medium** · Type: **Git commands**

## Context

The second commit on `main` changed the revenue formula and broke the dashboard. `main` is shared with the team, so history must not be rewritten.

## Starting repository

`main` has three commits: `Add revenue query`, a commit that changes `revenue.sql`, then `Document the revenue query`.

## Requirements

- Undo the changes of the second commit (the one before the last) with a new commit, using git's default revert message.
- Keep the last commit (the README change).
- Do not remove or rewrite any existing commit.

## Repository state that is checked

| Column | What is checked |
|---|---|
| `log_main` | commit messages on `main` (first parent, newest first) |
| `file_revenue_sql` | content of `revenue.sql` in the working folder |
| `file_readme_md` | content of `README.md` in the working folder |
| `status` | `git status --porcelain` lines (`clean` when nothing is left) |

## Notes

- Write one command per line (no `;`, `&&` or pipes). Lines starting with `#` are comments.
- Graded on Test cases 1-2 (public: their starting repositories are under *Data → setup*) and on a hidden check that starts from a different repository: use git, do not copy values.
