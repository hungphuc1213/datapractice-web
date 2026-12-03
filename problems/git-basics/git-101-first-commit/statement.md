# Your First Commit

> Course: **Git for Data Analysts** · Topic: **Git Basics: Repository, Commit & History** · Difficulty: **easy** · Type: **Git commands**

## Context

You start versioning the SQL reports of the analytics team. The folder already has a report and a README, plus a scratch file you do not want in the history.

## Starting repository

An initialised repository on `main` with no commit yet and three untracked files: `report.sql`, `README.md` and a scratch file (`scratch.txt` in Test case 1).

## Requirements

- Stage only `report.sql` and `README.md`.
- Commit them with the message `Add revenue report`.
- Leave the scratch file untracked.

## Repository state that is checked

| Column | What is checked |
|---|---|
| `log_main` | commit messages on `main` (first parent, newest first) |
| `files_main` | files committed in `main` with their content |
| `status` | `git status --porcelain` lines (`clean` when nothing is left) |

## Notes

- Write one command per line (no `;`, `&&` or pipes). Lines starting with `#` are comments.
- Graded on Test cases 1-2 (public: their starting repositories are under *Data → setup*) and on a hidden check that starts from a different repository: use git, do not copy values.
