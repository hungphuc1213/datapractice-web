## Approach

1. Two dicts: total value and number of orders per category.
2. Divide at the end, then sort by the value.

## Reference solution

```python
def aov_by_category(orders):
    value, count = {}, {}
    for o in orders:
        if o["status"].strip().lower() == "completed":
            c = o["category"]
            value[c] = value.get(c, 0) + o["qty"] * o["price"]
            count[c] = count.get(c, 0) + 1
    aov = {c: round(value[c] / count[c]) for c in value}
    return dict(sorted(aov.items(), key=lambda kv: -kv[1]))
```

## Common mistakes

- averages the unit price, ignoring the quantity
- includes cancelled and returned orders

## Try it yourself

Close this tab, rewrite `aov_by_category` from memory, **Run** it on the sample data and **Submit**.
