# Fast-forward a Finished Branch

> Course: **Git for Data Analysts** · Topic: **Working with Branches** · Difficulty: **medium** · Type: **Git commands**

## Context

`feature/dedupe` is finished and `main` has not moved since the branch was created. The team wants a linear history here, then the branch removed.

## Starting repository

`main` has one commit; `feature/dedupe` has two more commits on top of it. You are on `main`.

## Requirements

- Bring the two commits of `feature/dedupe` into `main` as a fast-forward (no merge commit).
- Delete `feature/dedupe` afterwards.
- Stay on `main`.

## Repository state that is checked

| Column | What is checked |
|---|---|
| `head` | current branch |
| `branches` | local branches |
| `log_main` | commit messages on `main` (first parent, newest first) |
| `parents_main` | number of parents of the commit `main` points to (2 = merge commit) |

## Notes

- Write one command per line (no `;`, `&&` or pipes). Lines starting with `#` are comments.
- Graded on Test cases 1-2 (public: their starting repositories are under *Data → setup*) and on a hidden check that starts from a different repository: use git, do not copy values.
