## Approach

1. `{**b, 'total': ...}` builds a new dict from `b`.
2. A comprehension returns a new list; the original dicts stay as they were.

## Reference solution

```python
def with_fee(bookings):
    return [{**b, "total": (b["price"] + 5000) * b["tickets"]} for b in bookings]
```

## Common mistakes

- adds `total` and changes `price` inside the caller's dicts

## Try it yourself

Close this tab, rewrite `run_with_fee` from memory, **Run** it on the sample data and **Submit**.
