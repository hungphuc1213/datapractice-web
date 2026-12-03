# Pull a Teammate's Work, then Push

> Course: **Git for Data Analysts** · Topic: **Remote Repositories: push, pull & fetch** · Difficulty: **medium** · Type: **Git commands**

## Context

A teammate pushed to `main` this morning. You must get their commit before adding yours, otherwise your push is rejected.

## Starting repository

Your local `main` tracks `origin/main` and is one commit behind it. Your working tree is clean.

## Requirements

- Bring your `main` up to date with `origin/main`.
- Create `notes.md` containing `Reviewed sales query` and commit it with the message `Add review notes`.
- Push `main` to `origin`.

## Repository state that is checked

| Column | What is checked |
|---|---|
| `log_main` | commit messages on `main` (first parent, newest first) |
| `remote_main` | commit messages of `main` on origin |
| `parents_main` | number of parents of the commit `main` points to (2 = merge commit) |
| `status` | `git status --porcelain` lines (`clean` when nothing is left) |

## Notes

- Write one command per line (no `;`, `&&` or pipes). Lines starting with `#` are comments.
- Graded on Test cases 1-2 (public: their starting repositories are under *Data → setup*) and on a hidden check that starts from a different repository: use git, do not copy values.
