## Approach

1. `git push -u origin <branch>` creates the branch on origin and records it as the upstream.
2. Afterwards `git status` shows ahead / behind against `origin/<branch>`.

## Reference commands

```bash
git push -u origin feature/retention
```

## Common mistakes

- pushes without `-u`, so no upstream is set
- pushes main instead of the feature branch

## Try again

Close this tab, type the commands again without looking, then **Run** and **Submit**.
