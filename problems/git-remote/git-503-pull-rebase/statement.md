# Keep main Linear with pull --rebase

> Course: **Git for Data Analysts** · Topic: **Remote Repositories: push, pull & fetch** · Difficulty: **hard** · Type: **Git commands**

## Context

You committed locally while a teammate pushed to `main`. The team does not want merge commits like `Merge branch 'main' of ...` on `main`.

## Starting repository

Local `main` has one commit that origin does not have; `origin/main` has one commit you do not have (different files).

## Requirements

- Get the teammate's commit and replay your local commit on top of it (no merge commit).
- Push `main` to `origin`.
- Both `main` and `origin/main` end with your commit on top of the teammate's.

## Repository state that is checked

| Column | What is checked |
|---|---|
| `log_main` | commit messages on `main` (first parent, newest first) |
| `parents_main` | number of parents of the commit `main` points to (2 = merge commit) |
| `remote_main` | commit messages of `main` on origin |
| `status` | `git status --porcelain` lines (`clean` when nothing is left) |

## Notes

- Write one command per line (no `;`, `&&` or pipes). Lines starting with `#` are comments.
- Graded on Test cases 1-2 (public: their starting repositories are under *Data → setup*) and on a hidden check that starts from a different repository: use git, do not copy values.
