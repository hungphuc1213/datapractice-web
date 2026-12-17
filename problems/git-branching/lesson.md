# Working with Branches

A branch lets you work on a change without disturbing anyone else: a new dashboard, an experiment with a metric definition, a bug fix. In git a branch is cheap, so professional teams create one for every piece of work and merge it back when it is reviewed.

## 1. What a branch really is

A branch is just a **named pointer to a commit**. When you commit on a branch, the pointer moves forward to the new commit. `HEAD` points to the branch you are on.

![Branches and HEAD are pointers](/lessons/git-branching/branch-pointer.svg)

```
A --- B --- C   <- main  <- HEAD
```

After `git switch -c feature/churn` and one commit:

```
A --- B --- C   <- main
             \
              D   <- feature/churn  <- HEAD
```

`main` did not move: the new work is isolated on `feature/churn`. Creating a branch copies nothing; it writes a 41-byte file.

## 2. Commands

| Command | What it does |
|---|---|
| `git branch` | List local branches (`*` marks the current one). `git branch -a` includes remote branches. |
| `git branch <name>` | Create a branch at the current commit (does not switch). |
| `git switch <name>` | Move to an existing branch (updates the working tree). |
| `git switch -c <name>` | Create a branch and switch to it. |
| `git branch -m <old> <new>` | Rename a branch. |
| `git branch -d <name>` | Delete a branch **only if it is merged** (safe). |
| `git branch -D <name>` | Force-delete, even if unmerged: its commits become unreachable. |
| `git log --oneline --graph --all` | See all branches as a graph. |

Older commands: `git checkout <name>` = `git switch <name>`, `git checkout -b <name>` = `git switch -c <name>`.

When you switch, git replaces the files in the working tree with the target branch's version. If you have uncommitted changes that would be overwritten, git refuses: commit them, stash them (topic 6) or discard them first.

## 3. Detached HEAD

`git switch --detach <commit>` (or `git checkout <hash>`) puts HEAD directly on a commit instead of a branch. Useful to look at an old version; but commits you make there belong to no branch. If you want to keep them, create a branch: `git switch -c rescue-work`.

## 4. Fast-forward merge

If `main` has not moved since you created your branch, merging is trivial: git just moves the `main` pointer forward to the tip of your branch. No new commit is created.

![A fast-forward merge](/lessons/git-branching/fast-forward.svg)

```
before:  A --- B   <- main          after git merge feature:
                \                     A --- B --- C --- D   <- main, feature
                 C --- D <- feature
```

```bash
git switch main
git merge --ff-only feature/dedupe   # refuses if a fast-forward is impossible
git branch -d feature/dedupe
```

When both branches have new commits, git needs a merge commit (topic 4).

## 5. Branch naming in data teams

Clear names make the branch list readable:

| Prefix | Use | Example |
|---|---|---|
| `feature/` | New report, model, metric | `feature/churn-dashboard` |
| `fix/` | Bug fix | `fix/revenue-double-count` |
| `hotfix/` | Urgent fix for production | `hotfix/null-division` |
| `experiment/` | Exploration that may be dropped | `experiment/new-attribution` |
| `docs/` | Documentation only | `docs/metric-dictionary` |

Use lowercase, hyphens, and include a ticket id if your team uses one (`feature/DA-142-churn-dashboard`).

## 6. Branching strategies (overview)

- **Feature branch workflow / GitHub flow**: `main` is always deployable; every change goes on a short-lived branch, reviewed through a pull request, then merged. The most common choice for data teams.
- **Git flow**: long-lived `develop` and `release/` branches; useful for software with versioned releases, heavy for analytics.
- **Trunk-based development**: very short branches (hours), merged to `main` many times a day behind feature flags.

Whatever the strategy: keep branches short-lived and merge often, so conflicts stay small.

## 7. Common mistakes

- Working directly on `main` instead of a branch.
- Forgetting which branch you are on: always check `git status` (first line) before committing.
- Creating the branch **after** committing on `main`: the commit stays on `main`.
- Using `-D` to delete a branch whose work was never merged.
- Long-lived branches that drift far from `main` and end in huge conflicts.

## Key takeaways

- A branch is a movable pointer to a commit; HEAD points to the current branch.
- `git switch -c <name>` before you start; commits go only to that branch.
- Rename with `branch -m`; delete merged branches with `branch -d` (`-D` forces).
- If `main` has not moved, merging is a fast-forward (`--ff-only` enforces it).
- Use clear prefixes (`feature/`, `fix/`, `hotfix/`) and keep branches short-lived.
