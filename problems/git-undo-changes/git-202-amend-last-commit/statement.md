# Fix the Last Commit

> Course: **Git for Data Analysts** · Topic: **Undoing Changes: restore, reset, revert & amend** · Difficulty: **easy** · Type: **Git commands**

## Context

You just committed the monthly report with a typo in the message and forgot to include the chart query. Nothing has been pushed yet.

## Starting repository

`main` has two commits; the last one is `Add montly report`. `chart.sql` is untracked.

## Requirements

- Add `chart.sql` to the last commit instead of creating a new commit.
- Change the message of that commit to `Add monthly report`.
- `main` still has exactly two commits.

## Repository state that is checked

| Column | What is checked |
|---|---|
| `log_main` | commit messages on `main` (first parent, newest first) |
| `files_main` | files committed in `main` with their content |
| `status` | `git status --porcelain` lines (`clean` when nothing is left) |

## Notes

- Amend only commits that are not pushed yet: it rewrites history.
- Write one command per line (no `;`, `&&` or pipes). Lines starting with `#` are comments.
- Graded on Test cases 1-2 (public: their starting repositories are under *Data → setup*) and on a hidden check that starts from a different repository: use git, do not copy values.
