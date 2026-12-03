## Approach

1. Sort with a tuple key.
2. Increase the rank only when the views change.

## Reference solution

```python
def dense_rank(shows):
    ordered = sorted(shows, key=lambda s: (-s["views"], s["title"]))
    result, rank, previous = [], 0, None
    for s in ordered:
        if s["views"] != previous:
            rank += 1
            previous = s["views"]
        result.append((rank, s["title"], s["views"]))
    return result
```

## Common mistakes

- rank = position (1, 2, 3...) even when views are equal
- standard rank with gaps (1, 1, 3)

## Try it yourself

Close this tab, rewrite `dense_rank` from memory, **Run** it on the sample data and **Submit**.
