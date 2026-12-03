## Approach

1. A branch name points to its latest commit, so `git cherry-pick develop` copies exactly that commit.
2. The copy is a new commit on `main` with the same changes and message.

## Reference commands

```bash
git cherry-pick develop
```

## Common mistakes

- merges develop, which brings the unfinished commit too
- cherry-picks the commit before the fix (the unfinished work)

## Try again

Close this tab, type the commands again without looking, then **Run** and **Submit**.
