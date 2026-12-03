## Approach

1. `defaultdict(list)` creates an empty list the first time a key is used.
2. Append, then build a sorted dict.

## Reference solution

```python
from collections import defaultdict


def titles_by_user(views):
    history = defaultdict(list)
    for v in views:
        history[v["user"]].append(v["title"])
    return {u: history[u] for u in sorted(history)}
```

## Common mistakes

- keeps each title once per user (set)
- sorts each user's titles A→Z (loses the viewing order)

## Try it yourself

Close this tab, rewrite `titles_by_user` from memory, **Run** it on the sample data and **Submit**.
