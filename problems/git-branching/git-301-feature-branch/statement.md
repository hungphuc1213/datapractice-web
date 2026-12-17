# Work on a Feature Branch

> Course: **Git for Data Analysts** · Topic: **Working with Branches** · Difficulty: **easy** · Type: **Git commands**

## Context

You start a churn report. Team rule: new work goes on its own branch, never directly on `main`.

## Starting repository

`main` has one commit (`kpi.sql`).

## Requirements

- Create the branch `feature/churn-report` from `main` and switch to it.
- Create `churn.sql` containing `SELECT * FROM churned_users;` and commit it with the message `Add churn report`.
- Switch back to `main` at the end; `main` must not contain the new commit.

## Repository state that is checked

| Column | What is checked |
|---|---|
| `head` | current branch |
| `branches` | local branches |
| `log_feature_churn_report` | commit messages on `feature/churn-report` (first parent, newest first) |
| `log_main` | commit messages on `main` (first parent, newest first) |

## Notes

- `git checkout -b <name>` is the older equivalent of `git switch -c <name>`.
- Write one command per line (no `;`, `&&` or pipes). Lines starting with `#` are comments.
- Graded on Test cases 1-2 (public: their starting repositories are under *Data → setup*) and on a hidden check that starts from a different repository: use git, do not copy values.
