# Rebase, Fast-forward and Tag a Release

> Course: **Git for Data Analysts** · Topic: **Rebase, Stash, Cherry-pick & Tags** · Difficulty: **hard** · Type: **Git commands**

## Context

Your scoring feature is ready. The team wants a linear `main` and a tag on every release.

## Starting repository

You are on `feature/scoring` (two commits). `main` received one commit after the branch was created; the commits change different files.

## Requirements

- Rebase `feature/scoring` onto `main`.
- Fast-forward `main` to the rebased branch (no merge commit).
- Tag the new tip of `main` as `v1.2` and finish on `main`.

## Repository state that is checked

| Column | What is checked |
|---|---|
| `head` | current branch |
| `log_main` | commit messages on `main` (first parent, newest first) |
| `parents_main` | number of parents of the commit `main` points to (2 = merge commit) |
| `tags` | tags |
| `log_v1_2` | commit messages on `v1.2` (first parent, newest first) |
| `merged_main` | branches already contained in `main` |

## Notes

- Write one command per line (no `;`, `&&` or pipes). Lines starting with `#` are comments.
- Graded on Test cases 1-2 (public: their starting repositories are under *Data → setup*) and on a hidden check that starts from a different repository: use git, do not copy values.
