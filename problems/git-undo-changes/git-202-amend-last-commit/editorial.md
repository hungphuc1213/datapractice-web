## Approach

1. Stage the forgotten file first: `git add chart.sql`.
2. `git commit --amend -m "..."` replaces the last commit with the staged snapshot and the new message.

## Reference commands

```bash
git add chart.sql
git commit --amend -m "Add monthly report"
```

## Common mistakes

- creates a third commit instead of amending the last one
- fixes the message but forgets to stage chart.sql before amending

## Try again

Close this tab, type the commands again without looking, then **Run** and **Submit**.
