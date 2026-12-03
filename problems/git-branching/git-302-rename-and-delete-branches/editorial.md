## Approach

1. `git branch -m <old> <new>` renames a branch; its commits stay.
2. `git branch -d <name>` deletes a branch only if it is merged (safe); `-D` would force it.

## Reference commands

```bash
git branch -m fix-typo fix/dashboard-typo
git branch -d old-experiment
```

## Common mistakes

- creates a new branch from main instead of renaming: the fix commit is not on it and fix-typo still exists
- renames correctly but does not delete old-experiment

## Try again

Close this tab, type the commands again without looking, then **Run** and **Submit**.
