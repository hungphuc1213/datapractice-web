# Merging & Resolving Conflicts

Branches are only useful if their work comes back together. Merging combines the histories of two branches; most of the time git does it automatically. When two people changed the **same lines**, git cannot guess which version is right and asks you to resolve a **conflict**. Resolving conflicts calmly and correctly is a daily skill in any shared repository.

## 1. Fast-forward vs merge commit

| Situation | What `git merge feature` does | History |
|---|---|---|
| `main` has not moved since the branch was created | **Fast-forward**: moves `main` to the tip of `feature` | Linear, no new commit |
| Both branches have new commits | **Three-way merge**: creates a **merge commit** with two parents | Shows that a branch was merged |

```
A --- B --- E ------- M   <- main   (M = merge commit, parents E and D)
       \             /
        C --- D -----     <- feature
```

Options:

- `git merge --no-ff feature`: always create a merge commit, even if a fast-forward was possible (keeps the feature visible as a unit).
- `git merge --ff-only feature`: only fast-forward, otherwise refuse.
- `git merge feature -m "Merge KPI cards"`: set the message of the merge commit.

Always merge **into** the branch you are on: to bring `feature` into `main`, first `git switch main`.

## 2. How git merges: the three-way merge

Git compares three versions of each file: the **merge base** (the last common commit), the current branch (**ours**) and the branch being merged (**theirs**).

![A three-way merge](/lessons/git-merging-conflicts/three-way-merge.svg)

- Changed only on one side → that change is taken automatically.
- Changed on both sides in **different places** → both changes are combined automatically.
- Changed on both sides in the **same lines** → **conflict**.

## 3. Anatomy of a conflict

`git merge` stops and reports:

![Conflict markers in a file](/lessons/git-merging-conflicts/conflict-markers.svg)

```text
CONFLICT (content): Merge conflict in config.yml
Automatic merge failed; fix conflicts and then commit the result.
```

`git status` lists the file under *Unmerged paths* (`UU config.yml`). Inside the file:

```text
<<<<<<< HEAD
threshold: 0.15
=======
threshold: 0.12
>>>>>>> feature/alert-threshold
```

- Between `<<<<<<< HEAD` and `=======`: **ours** (the current branch).
- Between `=======` and `>>>>>>>`: **theirs** (the branch being merged).

## 4. Resolving

1. Decide the correct final content: ours, theirs, or a combination written by hand.
2. Edit the file so it contains exactly that, **with no conflict markers left**. Shortcuts for whole files:
   - `git checkout --ours <file>` (or `git restore --ours <file>`): keep the current branch's version.
   - `git checkout --theirs <file>` (or `git restore --theirs <file>`): keep the merged branch's version.
3. Mark it resolved: `git add <file>`.
4. Finish the merge: `git commit` (git proposes a message; `-m` sets your own).

Changed your mind? `git merge --abort` returns to the state before the merge.

### Who is "ours"?

It depends on where you stand:

| You are on | You run | `--ours` | `--theirs` |
|---|---|---|---|
| `main` | `git merge feature` | `main` | `feature` |
| `feature` | `git merge main` | `feature` | `main` |

(During a **rebase** the roles are reversed: "ours" is the branch you are rebasing onto. See topic 6.)

## 5. Conflicts in data projects

- **SQL and YAML**: usually small text conflicts; read both versions and the business rule before choosing.
- **Notebooks (`.ipynb`)**: JSON with outputs and execution counts conflicts constantly. Clear outputs before committing, or use tools such as `nbdime` / `jupytext` to diff and merge notebooks as text.
- **Generated files / data files**: they should not be in git at all (`.gitignore`).
- **Metric definitions**: a conflict is often a real disagreement. Talk to the other author instead of silently picking one side.

## 6. Reducing conflicts

- Keep branches short-lived and merge `main` into them (or rebase) regularly.
- Make small, focused commits.
- Agree on formatting (SQL style, line endings) so reformatting does not touch every line.
- Split big files (one query per file, one model per file).

## 7. Common mistakes

- Merging in the wrong direction (being on `feature` when you meant to update `main`).
- Committing files that still contain `<<<<<<<` / `>>>>>>>` markers.
- Confusing `--ours` and `--theirs` when updating a feature branch from `main`.
- Resolving by always picking your own version without understanding the other change.
- Panicking in the middle of a merge: `git merge --abort` is always available until you commit.

## Key takeaways

- Fast-forward when `main` has not moved; otherwise a merge commit with two parents (`--no-ff` forces one).
- Conflicts happen when both sides changed the same lines; markers show ours vs theirs.
- Resolve: edit (or `checkout --ours/--theirs`), `git add`, `git commit`; or `git merge --abort`.
- "Ours" is the branch you are on; "theirs" is the branch you merge in.
- Short-lived branches and small commits keep conflicts small.
