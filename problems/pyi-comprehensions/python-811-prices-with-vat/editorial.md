## Approach

1. Pattern: `[expression for item in items]`.
2. The expression is `round(p * 1.1)`.

## Reference solution

```python
def with_vat(prices):
    return [round(p * 1.1) for p in prices]
```

## Common mistakes

- forgets to round
- returns only the VAT amount (p * 0.1)

## Try it yourself

Close this tab, rewrite `with_vat` from memory, **Run** it on the sample data and **Submit**.
