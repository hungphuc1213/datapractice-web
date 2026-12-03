## Approach

1. `Counter(list)` counts every value.
2. `.most_common(n)` returns the n biggest counts, ties in first-seen order.

## Reference solution

```python
from collections import Counter


def top_genres(genres, n):
    return Counter(genres).most_common(n)
```

## Common mistakes

- takes the last n of most_common(): the least watched
- sorts ties by name instead of first appearance

## Try it yourself

Close this tab, rewrite `top_genres` from memory, **Run** it on the sample data and **Submit**.
