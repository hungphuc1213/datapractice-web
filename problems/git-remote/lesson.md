# Remote Repositories: push, pull & fetch

Until now everything happened on your computer. Teams share work through a **remote repository**, usually hosted on GitHub, GitLab or Bitbucket. Every developer has a full copy of the history; `push` sends commits to the remote, `fetch` and `pull` bring other people's commits back.

## 1. Vocabulary

| Term | Meaning |
|---|---|
| **Remote** | Another copy of the repository, identified by a name and a URL. |
| **origin** | The default name of the remote you cloned from. |
| **Remote-tracking branch** | Your local, read-only picture of a branch on the remote: `origin/main`. Updated by `fetch` / `pull`. |
| **Upstream (tracking branch)** | The remote branch a local branch is linked to, e.g. `main` → `origin/main`. Lets you run `git push` / `git pull` without arguments and shows *ahead / behind* in `git status`. |
| **Clone** | A full local copy of a remote repository: `git clone <url>`. |

```bash
git remote -v                         # list remotes and their URLs
git remote add origin <url>           # connect an existing local repo to a remote
git clone https://github.com/org/analytics.git
```

## 2. push

`git push` uploads your commits on a branch to the remote branch.

```bash
git push -u origin feature/retention   # first push of a new branch: create it and set the upstream
git push                               # later pushes (upstream already set)
```

The push is **rejected** when the remote branch has commits you do not have:

```text
! [rejected]        main -> main (fetch first)
```

Never "fix" this with `git push --force` on a shared branch: it would delete your teammates' commits from the remote. Integrate their work first (pull), then push.

## 3. fetch vs pull

| Command | What it does | Changes your working tree? |
|---|---|---|
| `git fetch` | Downloads new commits and updates `origin/*` | No: safe to run anytime |
| `git pull` | `fetch` + integrate `origin/<branch>` into the current branch | Yes |
| `git pull --rebase` | `fetch` + **rebase** your local commits on top of `origin/<branch>` | Yes |

![fetch vs pull](/lessons/git-remote/fetch-vs-pull.svg)

`git fetch` then `git log --oneline main..origin/main` shows what teammates pushed before you decide how to integrate it.

### What pull does in each situation

- You have no new local commits → pull is a **fast-forward**: your branch simply moves forward.
- You and the remote both have new commits → a plain `git pull` creates a **merge commit** like `Merge branch 'main' of github.com:org/analytics`; `git pull --rebase` instead replays your commits on top, keeping history linear.

Many teams configure `git config pull.rebase true` so that pulling never creates those noise merge commits on shared branches.

## 4. A safe daily routine

```bash
git switch main
git pull                      # start from the latest main
git switch -c feature/funnel  # work on a branch
# ... edit, add, commit ...
git fetch
git rebase origin/main        # or: git merge origin/main, if the branch is shared
git push -u origin feature/funnel
# open a pull request on GitHub / GitLab
```

## 5. Pull requests and code review

On GitHub / GitLab you do not merge into `main` directly: you open a **pull request** (GitLab: merge request) from your branch. Teammates review the SQL, the metric logic and the tests, CI runs automated checks, and then the branch is merged (merge commit, squash or rebase, depending on the team's settings). For data teams, review catches wrong joins, double counting and definition drift before they reach a dashboard.

![From branch to merged pull request](/lessons/git-remote/pull-request-flow.svg)

Good pull requests are small, have a clear description (what changed, why, how it was tested, screenshots of the result), and link to the ticket.

## 6. Authentication (brief)

Pushing to a hosted remote requires credentials: an **SSH key** (`git@github.com:org/repo.git`) or **HTTPS with a personal access token**. Passwords are no longer accepted by GitHub for git operations. Never commit tokens into the repository.

## 7. Common mistakes

- Forgetting `-u` on the first push, then wondering why `git pull` asks for a branch.
- `git push --force` on `main` after a rejected push.
- Working for days without pulling, then facing a large conflict.
- Committing directly on `main` and pushing without review when the team uses pull requests.
- Thinking `origin/main` updates by itself: it only changes on `fetch` / `pull`.

## Key takeaways

- `origin` is the default remote; `origin/main` is your local picture of it, refreshed by `fetch`.
- `git push -u origin <branch>` publishes a branch and sets its upstream.
- `fetch` downloads only; `pull` = fetch + merge; `pull --rebase` keeps history linear.
- A rejected push means: integrate first, never force-push a shared branch.
- Share work through pull requests and review.
