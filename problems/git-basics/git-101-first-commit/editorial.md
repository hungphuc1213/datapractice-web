## Approach

1. `git add <file> <file>` stages exactly the files you name.
2. `git commit -m "..."` records the staged snapshot.
3. `git status` before committing shows what will be included.

## Reference commands

```bash
git add report.sql README.md
git commit -m "Add revenue report"
```

## Common mistakes

- stages everything with `git add .`, so the scratch file is committed too
- forgets to stage README.md

## Try again

Close this tab, type the commands again without looking, then **Run** and **Submit**.
