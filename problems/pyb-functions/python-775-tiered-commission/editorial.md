## Approach

1. Split the amount into the three bands with `min` / `max`.
2. Multiply each part by its rate and add them up.
3. Write it as a helper `tiered_commission(amount)`; you will reuse it.

## Reference solution

```python
def tiered_commission(amount):
    first = min(amount, 50_000_000) * 0.03
    second = min(max(amount - 50_000_000, 0), 50_000_000) * 0.05
    third = max(amount - 100_000_000, 0) * 0.07
    return round(first + second + third)


def tiered_commissions(sales):
    return [tiered_commission(s) for s in sales]
```

## Common mistakes

- applies one rate to the whole amount (7% on everything above 100M)
- the 5% band is not capped at 50,000,000 đ

## Try it yourself

Close this tab, rewrite `tiered_commissions` from memory, **Run** it on the sample data and **Submit**.
