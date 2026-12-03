## Approach

1. Slice the date text with `[:7]`.
2. Group like any dict total, then sort the keys (ISO text sorts by date).

## Reference solution

```python
def monthly_revenue(orders):
    totals = {}
    for o in orders:
        if o["status"].strip().lower() == "completed":
            month = o["order_date"][:7]
            totals[month] = totals.get(month, 0) + o["qty"] * o["price"]
    return {m: totals[m] for m in sorted(totals)}
```

## Common mistakes

- uses o['order_date'][5:7] ('03'): fine for one year, but loses the year
- keeps months in order of first appearance

## Try it yourself

Close this tab, rewrite `monthly_revenue` from memory, **Run** it on the sample data and **Submit**.
