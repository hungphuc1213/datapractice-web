## Approach

1. `echo text >> file` appends a line; `>` would overwrite the file.
2. Stage the modified file with `git add`, then commit.
3. `git diff` (before staging) shows the line you added.

## Reference commands

```bash
echo "-- reviewed by finance" >> report.sql
git add report.sql
git commit -m "Mark report as reviewed"
```

## Common mistakes

- uses `>` instead of `>>`, which replaces the whole file instead of appending
- stages the change but never runs `git commit`, so the history does not change

## Try again

Close this tab, type the commands again without looking, then **Run** and **Submit**.
