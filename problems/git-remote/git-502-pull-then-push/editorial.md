## Approach

1. `git pull` = `git fetch` + merge of `origin/main` (here a fast-forward).
2. Commit your change on top, then `git push` (upstream is already set).

## Reference commands

```bash
git pull
echo "Reviewed sales query" > notes.md
git add notes.md
git commit -m "Add review notes"
git push
```

## Common mistakes

- commits before pulling: `git pull` then adds a merge commit to main instead of a straight history
- commits locally but never pushes

## Try again

Close this tab, type the commands again without looking, then **Run** and **Submit**.
