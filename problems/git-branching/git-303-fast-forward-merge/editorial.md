## Approach

1. When `main` has not moved, `git merge feature/dedupe` just moves `main` forward.
2. `--ff-only` makes git refuse anything but a fast-forward.
3. Then `git branch -d` deletes the merged branch.

## Reference commands

```bash
git merge --ff-only feature/dedupe
git branch -d feature/dedupe
```

## Common mistakes

- uses `--no-ff`, which creates a merge commit instead of fast-forwarding
- force-deletes the branch without merging it: its commits are lost

## Try again

Close this tab, type the commands again without looking, then **Run** and **Submit**.
