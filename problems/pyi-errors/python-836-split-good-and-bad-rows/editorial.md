## Approach

1. A helper returns `(amount, reason)` and stops at the first problem.
2. Keep the `try` around `int()` only.

## Reference solution

```python
def check_row(r):
    if r["amount"] is None:
        return None, "missing_amount"
    try:
        amount = int(r["amount"])
    except ValueError:
        return None, "not_a_number"
    if amount < 0:
        return None, "negative"
    if r["currency"] is None or r["currency"].upper() != "VND":
        return None, "currency"
    return amount, None


def check_rows(rows):
    out = []
    for r in rows:
        amount, reason = check_row(r)
        out.append({"row_id": r["row_id"], "status": "ok" if reason is None else "bad", "amount": amount, "reason": reason})
    return out
```

## Common mistakes

- only accepts 'VND' in upper case
- checks the currency before the amount

## Try it yourself

Close this tab, rewrite `check_rows` from memory, **Run** it on the sample data and **Submit**.
