## Approach

1. `git merge` stops with CONFLICT in `config.yml`.
2. During a merge, `--ours` is the current branch (`main`) and `--theirs` is the branch being merged.
3. `git checkout --theirs config.yml`, then `git add` and `git commit -m "..."` finish the merge.

## Reference commands

```bash
git merge feature/alert-threshold
git checkout --theirs config.yml
git add config.yml
git commit -m "Merge alert threshold"
```

## Common mistakes

- keeps `--ours` (main's version) instead of `--theirs`
- commits the file with the conflict markers still inside

## Try again

Close this tab, type the commands again without looking, then **Run** and **Submit**.
