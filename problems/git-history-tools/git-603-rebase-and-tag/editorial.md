## Approach

1. `git rebase main` (on the feature branch) replays its commits on top of `main`.
2. `git switch main` + `git merge --ff-only feature/scoring` moves `main` forward.
3. `git tag v1.2` tags the commit HEAD points to: do it last, on `main`.

## Reference commands

```bash
git rebase main
git switch main
git merge --ff-only feature/scoring
git tag v1.2
```

## Common mistakes

- merges without rebasing: main gets a merge commit
- tags before rebasing, so v1.2 points to the old commit of the feature branch

## Try again

Close this tab, type the commands again without looking, then **Run** and **Submit**.
