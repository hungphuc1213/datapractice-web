## Approach

1. Clean the key before using it: `o['city'].strip().upper()`.

## Reference solution

```python
def revenue_by_city(orders):
    totals = {}
    for o in orders:
        if o["status"].strip().lower() == "completed":
            city = o["city"].strip().upper()
            totals[city] = totals.get(city, 0) + o["qty"] * o["price"]
    return {c: totals[c] for c in sorted(totals)}
```

## Common mistakes

- groups by the raw city text: 'HCM' and 'hcm ' are separate

## Try it yourself

Close this tab, rewrite `revenue_by_city` from memory, **Run** it on the sample data and **Submit**.
