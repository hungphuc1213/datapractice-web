## Approach

1. Loop over the items, compute each amount and keep a running total.
2. Build each line with an f-string (`.title()`, `{x:,}`).
3. After the loop, append the TOTAL line.

## Reference solution

```python
def invoice_lines(items):
    lines = []
    total = 0
    for it in items:
        amount = it["qty"] * it["price"]
        total += amount
        lines.append(f"{it['name'].title()} x{it['qty']}: {amount:,} đ")
    lines.append(f"TOTAL: {total:,} đ")
    return lines
```

## Common mistakes

- shows the unit price instead of qty × price
- forgets the TOTAL line

## Try it yourself

Close this tab, rewrite `invoice_lines` from memory, **Run** it on the sample data and **Submit**.
