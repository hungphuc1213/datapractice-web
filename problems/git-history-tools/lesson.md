# Rebase, Stash, Cherry-pick & Tags

These four tools handle situations every analyst meets: an urgent request while you are in the middle of something, a single fix that must reach production without the rest of a branch, a feature branch that should land on `main` as a clean line, and marking which version of the code produced a published report.

## 1. stash: park unfinished work

You are halfway through a change when an urgent bug arrives. You cannot commit half-done work, and switching branches may be refused or drag the change along. `git stash` saves your uncommitted changes and gives you a clean working tree.

![Stashing work in progress](/lessons/git-history-tools/stash.svg)

| Command | What it does |
|---|---|
| `git stash` (= `git stash push`) | Save tracked changes (staged and unstaged) and clean the working tree |
| `git stash push -u -m "wip funnel"` | Also stash untracked files (`-u`), with a description |
| `git stash list` | Show saved entries: `stash@{0}` is the latest |
| `git stash pop` | Re-apply the latest entry **and remove it** from the stash |
| `git stash apply` | Re-apply but **keep** the entry |
| `git stash drop` | Delete an entry |

```bash
git stash
git switch -c hotfix/divide-by-zero
# fix, add, commit
git switch main
git stash pop
```

The stash is local and easy to forget: prefer short stashes, and commit work in progress on a branch if it will last more than a few hours.

## 2. cherry-pick: copy one commit

`git cherry-pick <commit>` applies the changes of one commit onto the current branch as a **new** commit (same changes and message, new hash).

```bash
git switch main
git cherry-pick develop        # the latest commit of develop
git cherry-pick a3f9c2e        # any commit by hash
```

Typical use: a fix was made on a development branch and production needs it now, without the unfinished work around it. Use it sparingly: the same change now exists twice in the history, and merging the branches later may conflict.

## 3. rebase: replay a branch on a new base

Your branch started from an old `main`. `git rebase main` (while on the feature branch) takes your commits and replays them one by one on top of the current `main`:

![Rebasing a feature branch](/lessons/git-history-tools/rebase.svg)

```
before:                         after git rebase main:
A --- B --- E   <- main          A --- B --- E   <- main
       \                                      \
        C --- D   <- feature                   C' --- D'   <- feature
```

`C'` and `D'` have the same changes as `C` and `D` but new hashes: rebase **rewrites history**. Now `main` can fast-forward to the feature branch and the history stays linear:

```bash
git switch feature/scoring
git rebase main
git switch main
git merge --ff-only feature/scoring
```

### Merge or rebase?

| | Merge | Rebase |
|---|---|---|
| History | Keeps the real shape, adds merge commits | Linear, easier to read |
| Rewrites commits | No | Yes (new hashes) |
| Safe on shared branches | Yes | Only for commits nobody else has |

The golden rule applies: **rebase only commits that exist only on your side** (your local feature branch, or before you push). Never rebase a branch others are building on.

### Conflicts during a rebase

Rebase applies commits one at a time; a conflict stops it at that commit. Resolve the file, `git add <file>`, then `git rebase --continue`. `git rebase --abort` returns to the state before the rebase. Note that during a rebase **"ours" is the base branch** and **"theirs" is your commit being replayed**, the opposite of a merge.

`git rebase -i` (interactive) can reorder, squash and edit local commits before you share them; it opens an editor, so it is used on your own computer rather than in these exercises.

## 4. Tags: mark a release

A **tag** is a fixed name for a specific commit, typically a release: `v1.2`, `report-2026-Q3`.

```bash
git tag v1.2                          # lightweight tag on HEAD
git tag -a v1.2 -m "Churn model v1.2" # annotated tag (author, date, message): preferred for releases
git tag                               # list tags
git push origin v1.2                  # tags are not pushed automatically
```

Unlike a branch, a tag never moves. For analytics, tagging the commit that produced a published dashboard or a model version lets you reproduce the numbers months later.

Tag **after** the release commit is in place: a tag created before a rebase keeps pointing to the old commit.

## 5. Common mistakes

- `git stash apply` and forgetting to drop: the stash fills with old entries.
- Untracked files not stashed without `-u`.
- Cherry-picking many commits instead of merging the branch.
- Rebasing a branch that teammates have already pulled, then force-pushing.
- Tagging the wrong commit (before rebasing or on the wrong branch).

## Key takeaways

- `stash` parks uncommitted work; `pop` brings it back and removes the entry.
- `cherry-pick` copies one commit onto the current branch.
- `rebase` replays your commits on a new base for a linear history; only for unshared commits.
- During rebase conflicts: resolve, `add`, `rebase --continue` (or `--abort`).
- Tags mark releases; annotated tags are preferred; push them explicitly.
