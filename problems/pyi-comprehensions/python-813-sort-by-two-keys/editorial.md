## Approach

1. A key returning a tuple sorts by several criteria in order.
2. Negate the number you want descending.

## Reference solution

```python
def ranked_names(products):
    ordered = sorted(products, key=lambda p: (-p["rating"], p["price"]))
    return [p["name"] for p in ordered]
```

## Common mistakes

- reverse=True on (rating, price): ties put the expensive product first
- sorts by rating only

## Try it yourself

Close this tab, rewrite `ranked_names` from memory, **Run** it on the sample data and **Submit**.
