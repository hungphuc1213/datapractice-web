## Approach

1. `git pull --rebase` fetches, then replays your local commits on top of `origin/main`.
2. History stays linear, so `git push` is a fast-forward for origin.
3. Never `--force` a shared branch.

## Reference commands

```bash
git pull --rebase
git push
```

## Common mistakes

- pulls with a merge, which adds a merge commit to main
- force-pushes and deletes the teammate's commit from origin

## Try again

Close this tab, type the commands again without looking, then **Run** and **Submit**.
