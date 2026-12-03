## Approach

1. Loop over the orders.
2. Clean the status with `.strip().lower()` before comparing.
3. Add qty × price.

## Reference solution

```python
def completed_revenue(orders):
    total = 0
    for o in orders:
        if o["status"].strip().lower() == "completed":
            total += o["qty"] * o["price"]
    return total
```

## Common mistakes

- compares status == 'completed' without cleaning: 'Completed ' is missed
- counts cancelled and returned orders too

## Try it yourself

Close this tab, rewrite `completed_revenue` from memory, **Run** it on the sample data and **Submit**.
