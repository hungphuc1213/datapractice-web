# Unstage a File

> Course: **Git for Data Analysts** · Topic: **Undoing Changes: restore, reset, revert & amend** · Difficulty: **easy** · Type: **Git commands**

## Context

You ran `git add` on the pipeline config, but `secrets.env` slipped into the staging area too. It must not be committed.

## Starting repository

`main` has one commit. `pipeline.yml` and `secrets.env` are both staged.

## Requirements

- Remove `secrets.env` from the staging area but keep the file on disk.
- Commit `pipeline.yml` with the message `Add pipeline config`.
- `secrets.env` stays untracked.

## Repository state that is checked

| Column | What is checked |
|---|---|
| `log_main` | commit messages on `main` (first parent, newest first) |
| `files_main` | files committed in `main` with their content |
| `status` | `git status --porcelain` lines (`clean` when nothing is left) |
| `file_secrets_env` | content of `secrets.env` in the working folder |

## Notes

- `git reset HEAD <file>` does the same as `git restore --staged <file>` (older syntax).
- Write one command per line (no `;`, `&&` or pipes). Lines starting with `#` are comments.
- Graded on Test cases 1-2 (public: their starting repositories are under *Data → setup*) and on a hidden check that starts from a different repository: use git, do not copy values.
