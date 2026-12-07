# Git Basics: Repository, Commit & History

Analysts write SQL, notebooks, dbt models and dashboard definitions that change every week. Without version control you end up with `report_final_v3_REAL.sql`, no idea who changed a metric, and no way back when a query breaks. **Git** records every version of your project, lets several people work in parallel, and is the standard tool behind GitHub, GitLab and every modern data team.

## 1. Core concepts

| Term | Meaning |
|---|---|
| **Repository (repo)** | A project folder whose history git tracks. The history lives in the hidden `.git` folder. |
| **Commit** | A snapshot of the tracked files at one moment, with an author, a date, a message and a pointer to its parent commit(s). Identified by a hash such as `a3f9c2e`. |
| **Working tree** | The files you see and edit on disk. |
| **Staging area (index)** | The list of changes that will go into the next commit. |
| **HEAD** | A pointer to the commit (usually via a branch) you are currently on. |
| **Branch** | A movable name pointing to a commit (`main` by default). Covered in topic 3. |

![Working directory, staging area and repository](/lessons/git-basics/three-areas.svg)

### The three areas

```
working tree  --git add-->  staging area  --git commit-->  repository (history)
     ^                                                          |
     +------------------- git restore / git checkout -----------+
```

You edit files in the working tree, choose which changes to include with `git add`, and record them with `git commit`. The staging area lets you commit **part** of your work: for example the finished query but not the scratch file.

### File states

| State | Meaning | Shown by `git status` as |
|---|---|---|
| Untracked | New file git has never recorded | `??` |
| Modified | Tracked file changed, not staged | ` M` (red) |
| Staged | Change added to the next commit | `M ` / `A ` (green) |
| Committed / unmodified | Same as the last commit | not listed |

## 2. The everyday commands

| Command | What it does |
|---|---|
| `git init` | Turn the current folder into a repository (creates `.git`). |
| `git status` | Show branch, staged, modified and untracked files. Run it constantly. |
| `git add <file>` | Stage a file (new or modified). `git add <folder>` stages a whole folder. |
| `git add .` | Stage **everything** under the current folder, including files you may not want. Use with care. |
| `git commit -m "message"` | Record the staged snapshot. |
| `git log` | List commits, newest first. `git log --oneline --graph --all` gives a compact graph. |
| `git diff` | Changes in the working tree not yet staged. `git diff --staged` shows what will be committed. |
| `git show <commit>` | Details and diff of one commit. |

![The everyday git loop](/lessons/git-basics/daily-loop.svg)

A typical cycle:

```bash
git status
git add revenue.sql README.md
git diff --staged
git commit -m "Add revenue report"
git log --oneline
```

## 3. Writing good commit messages

Commit messages are the documentation of your project's history. Good messages:

- Use the **imperative mood**, like a command: `Add churn query`, `Fix revenue filter`, not `added stuff`.
- Have a short first line (about 50 characters) describing **what** changed; add details on the following lines if needed (why, how).
- Describe one logical change per commit: "Add churn query" and "Rename columns in dashboard" are two commits.

Bad: `update`, `fix`, `wip`, `final`. Good: `Exclude test accounts from conversion rate`.

## 4. .gitignore: what must never be committed

Some files must stay out of the history:

| Never commit | Why |
|---|---|
| Raw data exports (`*.csv`, `*.parquet`, `data/`) | Large, change often, may contain personal data |
| Secrets (`.env`, API keys, passwords) | Anyone with access to the repo would see them, forever |
| Generated files (`__pycache__/`, `.ipynb_checkpoints/`, build outputs) | They can be recreated |
| Personal editor settings (`.vscode/`, `.DS_Store`) | Noise for other people |

A `.gitignore` file lists patterns git must ignore:

```text
*.csv
data/
.env
__pycache__/
```

Important: `.gitignore` only affects **untracked** files. If a file is already committed, adding it to `.gitignore` does not remove it; you also need `git rm --cached <file>`. And once a secret is committed, consider it leaked: rotate the password.

## 5. Configuring git once

Before your first commit on a new computer:

```bash
git config --global user.name "Your Name"
git config --global user.email "you@company.com"
git config --global init.defaultBranch main
```

Without `--global` the setting applies only to the current repository.

## 6. Common mistakes

- Using `git add .` blindly and committing data files, secrets or scratch files.
- Committing without checking `git status` / `git diff --staged` first.
- One giant commit at the end of the week instead of small logical commits.
- Vague messages that make the history useless.
- Adding a file to `.gitignore` after it was committed and expecting it to disappear.

## Key takeaways

- Working tree → `git add` → staging area → `git commit` → history.
- `git status` tells you where every file is; `git diff --staged` shows what you are about to commit.
- Stage files by name when only some changes belong in the commit.
- Write imperative, specific commit messages, one logical change per commit.
- Keep data, secrets and generated files out with `.gitignore`, written before staging.
