## Approach

1. A bare `*` in the signature makes every parameter after it keyword-only.
2. Pick the bigger discount with a conditional expression.

## Reference solution

```python
def ticket_price(base, *, member=False, student=False):
    discount = 0.2 if student else 0.1 if member else 0
    return round(base * (1 - discount))
```

## Common mistakes

- flags are normal parameters: positional calls still work
- adds both discounts (30%)

## Try it yourself

Close this tab, rewrite `run_prices` from memory, **Run** it on the sample data and **Submit**.
