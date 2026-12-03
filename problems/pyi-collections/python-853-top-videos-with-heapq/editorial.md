## Approach

1. `heapq.nlargest(n, items, key=...)` returns the n largest by the key.
2. For "title A→Z" inside a largest-first key, negate the characters (or sort the 5 results again with a tuple key).

## Reference solution

```python
import heapq


def top_videos(videos):
    best = heapq.nlargest(5, videos, key=lambda v: (v["views"], [-ord(c) for c in v["title"]]))
    return [(v["title"], v["views"]) for v in best]
```

## Common mistakes

- key=views only: ties keep heap order, not title A→Z
- key=title: the 5 last titles alphabetically, not the most viewed

## Try it yourself

Close this tab, rewrite `top_videos` from memory, **Run** it on the sample data and **Submit**.
