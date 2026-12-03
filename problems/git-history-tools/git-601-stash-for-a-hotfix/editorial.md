## Approach

1. `git stash` saves and removes uncommitted changes, leaving a clean working tree.
2. Do the hotfix on its own branch.
3. `git stash pop` re-applies the change and removes it from the stash.

## Reference commands

```bash
git stash
git switch -c hotfix/divide-by-zero
echo "SELECT * FROM orders WHERE amount > 0;" > report.sql
git add report.sql
git commit -m "Fix divide by zero"
git switch main
git stash pop
```

## Common mistakes

- does not stash: the hotfix overwrites the unfinished change, which is lost
- uses `git stash apply`, which restores the change but keeps the stash entry

## Try again

Close this tab, type the commands again without looking, then **Run** and **Submit**.
