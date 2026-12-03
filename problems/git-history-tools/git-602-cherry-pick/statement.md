# Copy One Fix with cherry-pick

> Course: **Git for Data Analysts** · Topic: **Rebase, Stash, Cherry-pick & Tags** · Difficulty: **medium** · Type: **Git commands**

## Context

The latest commit on `develop` fixes the time zone of the reports. Production (`main`) needs that fix now, but not the unfinished work that is also on `develop`.

## Starting repository

You are on `main`. `develop` has two commits that `main` does not have: unfinished work, then the fix (the latest commit).

## Requirements

- Copy only the latest commit of `develop` onto `main`, keeping its message.
- Do not bring the other commit of `develop`.
- Leave `develop` unchanged.

## Repository state that is checked

| Column | What is checked |
|---|---|
| `head` | current branch |
| `log_main` | commit messages on `main` (first parent, newest first) |
| `files_main` | files committed in `main` with their content |
| `log_develop` | commit messages on `develop` (first parent, newest first) |

## Notes

- Write one command per line (no `;`, `&&` or pipes). Lines starting with `#` are comments.
- Graded on Test cases 1-2 (public: their starting repositories are under *Data → setup*) and on a hidden check that starts from a different repository: use git, do not copy values.
