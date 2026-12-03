## Approach

1. `totals.get(cat, 0) + amount` adds to the current total (0 the first time).

## Reference solution

```python
def revenue_by_category(orders):
    totals = {}
    for o in orders:
        amount = o["qty"] * o["price"]
        totals[o["category"]] = totals.get(o["category"], 0) + amount
    return totals
```

## Common mistakes

- assigns the line amount instead of adding to the total
- adds the price only (forgets the quantity)

## Try it yourself

Close this tab, rewrite `revenue_by_category` from memory, **Run** it on the sample data and **Submit**.
