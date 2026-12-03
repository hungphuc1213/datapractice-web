## Approach

1. `HEAD~1` is the commit before the last one.
2. `git revert --no-edit HEAD~1` adds a commit that undoes it, with the default message `Revert "..."`.
3. Revert keeps history intact, so it is safe on shared branches; `reset` rewrites it.

## Reference commands

```bash
git revert --no-edit HEAD~1
```

## Common mistakes

- uses `git reset --hard`, which deletes the last two commits from history instead of adding a revert commit
- reverts the last commit (README) instead of the one before it

## Try again

Close this tab, type the commands again without looking, then **Run** and **Submit**.
