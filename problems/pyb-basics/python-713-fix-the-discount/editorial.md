## Approach

1. `*` and `/` run before `-`: put `1 - pct / 100` in parentheses.
2. Then multiply and round.

## Reference solution

```python
def price_after_discount(price, pct):
    return round(price * (1 - pct / 100))
```

## Common mistakes

- operator precedence: price * 1 - pct / 100 subtracts a tiny number instead of a percentage
- subtracts the percentage as đồng (price - pct)

## Try it yourself

Close this tab, rewrite `price_after_discount` from memory, **Run** it on the sample data and **Submit**.
