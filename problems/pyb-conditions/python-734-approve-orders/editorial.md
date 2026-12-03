## Approach

1. Write the rule as `paid and (in_stock or backorder_ok)`.
2. Evaluate it for each order.

## Reference solution

```python
def approve(orders):
    return [o["paid"] and (o["in_stock"] or o["backorder_ok"]) for o in orders]
```

## Common mistakes

- no parentheses: an unpaid order with backorder_ok is approved
- requires paid and in stock and backorder

## Try it yourself

Close this tab, rewrite `approve` from memory, **Run** it on the sample data and **Submit**.
