## Approach

1. Stay on the branch that receives the changes (`main`).
2. `git merge <branch> -m "..."` creates the merge commit with your message when both branches moved.

## Reference commands

```bash
git merge feature/kpi-cards -m "Merge KPI cards"
```

## Common mistakes

- merges main into the feature branch instead of the feature into main
- keeps git's default message instead of `Merge KPI cards`

## Try again

Close this tab, type the commands again without looking, then **Run** and **Submit**.
