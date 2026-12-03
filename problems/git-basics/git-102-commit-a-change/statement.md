# Commit a Change

> Course: **Git for Data Analysts** · Topic: **Git Basics: Repository, Commit & History** · Difficulty: **easy** · Type: **Git commands**

## Context

Your manager reviewed `report.sql`. You add a review note at the end of the file and record the change.

## Starting repository

`main` has one commit containing `report.sql` and `README.md`; the working tree is clean.

## Requirements

- Append the line `-- reviewed by finance` to the end of `report.sql` (keep the existing lines).
- Commit only that change with the message `Mark report as reviewed`.
- The working tree must be clean afterwards.

## Repository state that is checked

| Column | What is checked |
|---|---|
| `log_main` | commit messages on `main` (first parent, newest first) |
| `file_report_sql` | content of `report.sql` in the working folder |
| `status` | `git status --porcelain` lines (`clean` when nothing is left) |

## Notes

- Write one command per line (no `;`, `&&` or pipes). Lines starting with `#` are comments.
- Graded on Test cases 1-2 (public: their starting repositories are under *Data → setup*) and on a hidden check that starts from a different repository: use git, do not copy values.
