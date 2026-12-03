# Push a New Branch

> Course: **Git for Data Analysts** · Topic: **Remote Repositories: push, pull & fetch** · Difficulty: **easy** · Type: **Git commands**

## Context

Your retention query is ready for review. The branch exists only on your computer; you publish it to `origin` and link it so that future `git push` / `git pull` work without arguments.

## Starting repository

`origin` has `main`. You are on the local branch `feature/retention`, one commit ahead of `main`.

## Requirements

- Push `feature/retention` to `origin`.
- Set `origin/feature/retention` as its upstream in the same command.
- Do not change `main` on origin.

## Repository state that is checked

| Column | What is checked |
|---|---|
| `remote_feature_retention` | commit messages of `feature/retention` on origin |
| `upstream_feature_retention` | upstream (tracking branch) of `feature/retention` |
| `remote_main` | commit messages of `main` on origin |

## Notes

- Write one command per line (no `;`, `&&` or pipes). Lines starting with `#` are comments.
- Graded on Test cases 1-2 (public: their starting repositories are under *Data → setup*) and on a hidden check that starts from a different repository: use git, do not copy values.
