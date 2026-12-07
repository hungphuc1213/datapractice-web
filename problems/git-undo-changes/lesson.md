# Undoing Changes: restore, reset, revert & amend

Everyone stages the wrong file, commits too early or breaks a query. Git can undo almost anything, but the right command depends on **where** the change is (working tree, staging area, a local commit, a pushed commit) and on whether other people already have it. Choosing wrong can lose work or break your teammates' history.

## 1. Undo map

| Situation | Command | Effect |
|---|---|---|
| Discard edits to a file (not staged) | `git restore <file>` | File goes back to the last committed (or staged) version. **The edits are lost.** |
| Unstage a file, keep the edits | `git restore --staged <file>` | File leaves the staging area; working tree unchanged. |
| Stop tracking a committed file, keep it on disk | `git rm --cached <file>` | Removed from the next commit, file stays (add it to `.gitignore`). |
| Fix the last commit (message or forgotten file), **not pushed** | `git commit --amend` | Replaces the last commit with a new one. |
| Throw away local commits, **not pushed** | `git reset` (see below) | Moves the branch pointer back. |
| Undo a commit that is **already shared** | `git revert <commit>` | Adds a new commit that applies the opposite change. History is kept. |

![Which undo command to use](/lessons/git-undo-changes/undo-map.svg)

Older tutorials use `git checkout -- <file>` for `git restore <file>` and `git reset HEAD <file>` for `git restore --staged <file>`. They still work.

## 2. Amending the last commit

You committed but forgot a file, or made a typo in the message:

```bash
git add chart.sql
git commit --amend -m "Add monthly report"
```

`--amend` does not edit the old commit: it creates a **new** commit (new hash) that replaces it. `git commit --amend --no-edit` keeps the message and only adds the staged changes.

## 3. reset: moving the branch pointer

`git reset <commit>` moves the current branch to `<commit>`. The three modes differ in what happens to the changes of the commits you "remove":

| Mode | Branch moves | Staging area | Working tree | Use it to |
|---|---|---|---|---|
| `--soft` | yes | keeps the changes staged | unchanged | Squash several local commits into one |
| `--mixed` (default) | yes | changes unstaged | unchanged | Redo the commits with a different grouping |
| `--hard` | yes | reset | **reset: changes deleted** | Throw away local work completely |

Relative references help: `HEAD~1` is the parent of HEAD, `HEAD~2` its grandparent.

```bash
git reset --soft HEAD~2     # undo the last 2 commits, keep their changes staged
git commit -m "Add churn dashboard"
```

`--hard` is the most dangerous command in daily use: uncommitted changes are gone. (Commits are usually recoverable for a while with `git reflog`, but do not rely on it.)

## 4. revert: undoing shared history safely

When a commit is already on a shared branch (`main`, pushed), **do not** reset: teammates have that commit, and rewriting it creates diverging histories and forced pushes. Use revert:

![reset vs revert](/lessons/git-undo-changes/reset-vs-revert.svg)

```bash
git revert HEAD~1             # undo the commit before the last one
git revert --no-edit a3f9c2e  # keep the default message "Revert \"...\""
```

Revert adds a new commit whose changes are the exact opposite of the target commit. Nothing is deleted; the history tells the full story ("we changed the formula, then reverted it").

If later commits touched the same lines, revert can stop with a conflict, which you resolve like a merge conflict (topic 4).

## 5. The golden rule

> **Never rewrite history that others already have.**

Commands that rewrite history: `commit --amend`, `reset`, `rebase`, `push --force`. Use them freely on commits that exist only on your computer. On shared branches, use `revert`.

## 6. Decision guide

1. Is the change only in the working tree? → `git restore <file>` (or keep it).
2. Is it staged but should not be? → `git restore --staged <file>`.
3. Is it in the last local commit? → `git commit --amend`.
4. Are there several bad local commits? → `git reset --soft/--mixed/--hard`.
5. Is the commit pushed / shared? → `git revert`.

## 7. Common mistakes

- `git restore <file>` when you meant `--staged`: your edits are discarded.
- `git reset --hard` with uncommitted work you still needed.
- Amending or resetting commits that were already pushed, then force-pushing over teammates' work.
- `git rm <file>` (deletes from disk) when you only wanted to stop tracking it (`--cached`).
- Reverting the wrong commit because `HEAD~1` was miscounted: check with `git log --oneline` first.

## Key takeaways

- Working tree: `restore`; staging area: `restore --staged`; last local commit: `commit --amend`.
- `reset` moves the branch: `--soft` keeps changes staged, `--mixed` unstaged, `--hard` deletes them.
- `revert` adds an opposite commit and keeps history: the safe choice for shared branches.
- Never rewrite history others already have.
