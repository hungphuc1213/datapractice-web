## Approach

1. Write the patterns with `echo ... > .gitignore` (first line) and `>>` (next lines).
2. `*.csv` matches CSV files in every folder.
3. .gitignore only affects untracked files: write it before staging anything else.

## Reference commands

```bash
echo "*.csv" > .gitignore
echo ".env" >> .gitignore
git add .gitignore
git commit -m "Ignore data files and secrets"
```

## Common mistakes

- runs `git add .` before writing .gitignore: the CSV files and .env are staged and committed anyway
- ignores CSV files but forgets `.env`, so the secret file stays visible

## Try again

Close this tab, type the commands again without looking, then **Run** and **Submit**.
