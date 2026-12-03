# Stash Your Work for a Hotfix

> Course: **Git for Data Analysts** · Topic: **Rebase, Stash, Cherry-pick & Tags** · Difficulty: **easy** · Type: **Git commands**

## Context

You are halfway through editing `report.sql` when an urgent bug comes in. You park your unfinished change, fix the bug on its own branch, then continue where you were.

## Starting repository

You are on `main` with an uncommitted change in `report.sql`.

## Requirements

- Stash the unfinished change.
- Create `hotfix/divide-by-zero` from `main`, replace the content of `report.sql` with `SELECT * FROM orders WHERE amount > 0;` and commit it with the message `Fix divide by zero`.
- Return to `main` and restore your unfinished change; the stash must be empty.

## Repository state that is checked

| Column | What is checked |
|---|---|
| `head` | current branch |
| `branches` | local branches |
| `log_hotfix_divide_by_zero` | commit messages on `hotfix/divide-by-zero` (first parent, newest first) |
| `files_hotfix_divide_by_zero` | files committed in `hotfix/divide-by-zero` with their content |
| `stash` | number of stash entries |
| `status` | `git status --porcelain` lines (`clean` when nothing is left) |
| `file_report_sql` | content of `report.sql` in the working folder |

## Notes

- Write one command per line (no `;`, `&&` or pipes). Lines starting with `#` are comments.
- Graded on Test cases 1-2 (public: their starting repositories are under *Data → setup*) and on a hidden check that starts from a different repository: use git, do not copy values.
