## Approach

1. Multiply by 1.08 (100% of the bill + 8% tax).
2. Round the result with `round(x)`.

## Reference solution

```python
def add_vat(amount):
    with_vat = amount * 1.08
    return round(with_vat)
```

## Common mistakes

- forgets to round: returns 37800.54 instead of 37801
- returns only the VAT (amount × 0.08), not the bill with VAT

## Try it yourself

Close this tab, rewrite `add_vat` from memory, **Run** it on the sample data and **Submit**.
