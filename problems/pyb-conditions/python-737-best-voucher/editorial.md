## Approach

1. Start each order with `(None, 0)`.
2. Check each voucher with its own `if` and keep it when it beats the current best.
3. Use `>` (not `>=`) so ties keep the earlier voucher.

## Reference solution

```python
def best_vouchers(orders):
    result = []
    for o in orders:
        best_code, best = None, 0
        if o["is_new"] and o["total"] >= 200_000 and 50_000 > best:
            best_code, best = "NEW50", 50_000
        if o["total"] >= 1_000_000:
            big = min(round(o["total"] * 0.1), 150_000)
            if big > best:
                best_code, best = "BIG10", big
        if o["items"] >= 5 and 30_000 > best:
            best_code, best = "MULTI", 30_000
        result.append((best_code, best))
    return result
```

## Common mistakes

- forgets the 150,000 đ cap of BIG10
- uses if/elif: takes the first voucher that applies, not the best one

## Try it yourself

Close this tab, rewrite `best_vouchers` from memory, **Run** it on the sample data and **Submit**.
