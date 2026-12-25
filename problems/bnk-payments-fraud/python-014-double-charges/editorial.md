## Approach

1. Sort by card, merchant, amount and time.
2. `groupby(…)['minute'].diff()` gives the gap with the previous payment of the group.
3. Start from all merchants, join the double charges and fill with 0.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(payments):
    p = payments[payments["status"] == "success"].sort_values(["card_id", "merchant", "amount", "minute", "payment_id"])
    gap = p.groupby(["card_id", "merchant", "amount"])["minute"].diff()
    d = p[gap <= 5]
    g = d.groupby("merchant").agg(double_charges=("payment_id", "count"), amount_to_refund=("amount", "sum"))
    n = payments[payments["status"] == "success"].groupby("merchant")["payment_id"].count().rename("successful_payments")
    out = n.to_frame().join(g).fillna(0).astype("int64").reset_index()
    out["double_rate_pct"] = (out["double_charges"] / out["successful_payments"] * 100).round(2)
    return out.sort_values("merchant")
```

## Common mistakes

- Keeps failed payments, so a normal retry looks like a double charge
- Uses < 5 and misses the payments exactly 5 minutes later
- Treats any repeated purchase as a double charge

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
