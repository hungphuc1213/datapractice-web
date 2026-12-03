## Approach

1. Stay on `feature/new-metrics` and run `git merge main`.
2. Now `--ours` is your feature branch and `--theirs` is `main`.
3. `git checkout --ours metrics.yml`, `git add`, `git commit -m "..."`.

## Reference commands

```bash
git merge main
git checkout --ours metrics.yml
git add metrics.yml
git commit -m "Merge main into feature/new-metrics"
```

## Common mistakes

- keeps main's version (`--theirs`): your new definition is lost
- merges the feature into main instead of updating the feature branch

## Try again

Close this tab, type the commands again without looking, then **Run** and **Submit**.
