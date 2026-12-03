## Approach

1. `set(banned)` once; then `v in blocked` is O(1).
2. Count the bot views, subtract from the total.

## Reference solution

```python
def clean_view_count(views, banned):
    blocked = set(banned)
    bots = sum(1 for v in views if v in blocked)
    return (len(views) - bots, bots)
```

## Common mistakes

- returns (bot_views, clean_views)
- counts distinct users instead of views

## Try it yourself

Close this tab, rewrite `clean_view_count` from memory, **Run** it on the sample data and **Submit**.
