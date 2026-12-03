## Approach

1. `git restore --staged <file>` moves the file out of the staging area; the content on disk is unchanged.
2. Then commit what is still staged.

## Reference commands

```bash
git restore --staged secrets.env
git commit -m "Add pipeline config"
```

## Common mistakes

- deletes secrets.env from disk instead of only unstaging it
- commits without unstaging, so the secret file enters the history

## Try again

Close this tab, type the commands again without looking, then **Run** and **Submit**.
