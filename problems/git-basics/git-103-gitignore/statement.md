# Keep Data and Secrets out of Git

> Course: **Git for Data Analysts** · Topic: **Git Basics: Repository, Commit & History** · Difficulty: **medium** · Type: **Git commands**

## Context

Data exports and the database password must never be committed. You add a `.gitignore` so git stops showing them.

## Starting repository

`main` has one commit (`query.sql`). Untracked: `data/raw_sales.csv`, another CSV export in the root folder (`export.csv` in Test case 1) and `.env`.

## Requirements

- Create `.gitignore` with exactly two lines: `*.csv` then `.env`.
- Commit only `.gitignore`, with the message `Ignore data files and secrets`.
- `git status` must then be clean: no CSV file and no `.env` is committed or shown.

## Repository state that is checked

| Column | What is checked |
|---|---|
| `log_main` | commit messages on `main` (first parent, newest first) |
| `files_main` | files committed in `main` with their content |
| `status` | `git status --porcelain` lines (`clean` when nothing is left) |

## Notes

- Write one command per line (no `;`, `&&` or pipes). Lines starting with `#` are comments.
- Graded on Test cases 1-2 (public: their starting repositories are under *Data → setup*) and on a hidden check that starts from a different repository: use git, do not copy values.
