## Approach

1. `all(cond for x in xs)` / `any(cond for x in xs)` take a generator of booleans.
2. A filtered comprehension gives the ids.

## Reference solution

```python
def audit(orders):
    return {
        "all_paid": all(o["paid"] for o in orders),
        "any_unshipped": any(not o["shipped"] for o in orders),
        "paid_not_shipped": [o["order_id"] for o in orders if o["paid"] and not o["shipped"]],
    }
```

## Common mistakes

- uses any() for all_paid
- any_unshipped computed as not any(shipped)

## Try it yourself

Close this tab, rewrite `audit` from memory, **Run** it on the sample data and **Submit**.
