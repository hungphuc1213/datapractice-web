## Approach

1. Keep two dicts: order counts per customer, and spend per customer per category (a dict inside a dict).
2. For each customer, find the category with the largest spend.
3. Build the result dict in sorted customer order.

## Reference solution

```python
def customer_profiles(orders):
    spend = {}
    counts = {}
    for o in orders:
        c = o["customer"]
        counts[c] = counts.get(c, 0) + 1
        cats = spend.setdefault(c, {})
        cats[o["category"]] = cats.get(o["category"], 0) + o["amount"]
    result = {}
    for c in sorted(spend):
        cats = spend[c]
        top = None
        for cat, value in cats.items():
            if top is None or value > cats[top]:
                top = cat
        result[c] = {"orders": counts[c], "total": sum(cats.values()), "top_category": top}
    return result
```

## Common mistakes

- top_category = category bought most often, not with the highest spend
- top_category = category of the single biggest order

## Try it yourself

Close this tab, rewrite `customer_profiles` from memory, **Run** it on the sample data and **Submit**.
