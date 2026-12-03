## Approach

1. Skip non-completed orders first (`continue`).
2. Put only the conversion inside `try`; in `except` count the bad row and `continue`.

## Reference solution

```python
def safe_revenue(orders):
    total, bad = 0, 0
    for o in orders:
        if not o["status"].strip().lower() == "completed":
            continue
        try:
            price = int(o["price"])
        except (ValueError, TypeError):
            bad += 1
            continue
        total += o["qty"] * price
    return (total, bad)
```

## Common mistakes

- counts bad prices in cancelled / returned orders too
- uses price 0 for bad rows but does not count them

## Try it yourself

Close this tab, rewrite `safe_revenue` from memory, **Run** it on the sample data and **Submit**.
