## Approach

1. Normalise the type, then validate it.
2. Convert the amount in a small try block.
3. Accumulate into a dict keyed by type; compute net at the end.

## Reference solution

```python
def clean_summary(txns):
    out = {"clean": 0, "bad_type": 0, "bad_amount": 0, "topup": 0, "pay": 0, "refund": 0}
    for t in txns:
        kind = t["type"].strip().lower()
        if kind not in ("topup", "pay", "refund"):
            out["bad_type"] += 1
            continue
        try:
            amount = int(t["amount"])
        except (ValueError, TypeError):
            out["bad_amount"] += 1
            continue
        out["clean"] += 1
        out[kind] += amount
    out["net"] = out["topup"] - out["pay"] + out["refund"]
    return out
```

## Common mistakes

- net = topup + pay + refund
- compares the raw type: 'TopUp ' and 'PAY' become bad types

## Try it yourself

Close this tab, rewrite `clean_summary` from memory, **Run** it on the sample data and **Submit**.
