## Approach

1. `git switch -c <name>` creates a branch at the current commit and moves HEAD to it.
2. Commits now go to the new branch only.
3. `git switch main` moves back.

## Reference commands

```bash
git switch -c feature/churn-report
echo "SELECT * FROM churned_users;" > churn.sql
git add churn.sql
git commit -m "Add churn report"
git switch main
```

## Common mistakes

- commits on main first and creates the branch afterwards, so main contains the new commit
- does the work correctly but does not switch back to main

## Try again

Close this tab, type the commands again without looking, then **Run** and **Submit**.
