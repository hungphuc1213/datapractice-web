## Approach

1. One row per customer, sorted by `customer_id`.
2. Write a small function and use it three times.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(orders):
    end = pd.Timestamp("2026-06-30")
    c = orders.groupby("customer_id").agg(last=("order_date", "max"), frequency=("amount", "size"), monetary=("amount", "sum")).reset_index()
    c["recency_days"] = (end - c["last"]).dt.days
    def score(s):
        return np.ceil(s.rank(method="first") / len(s) * 5).astype(int)
    c = c.sort_values("customer_id")
    c["r"] = 6 - score(c["recency_days"])
    c["f"] = score(c["frequency"])
    c["m"] = score(c["monetary"])
    c["rfm"] = c["r"].astype(str) + c["f"].astype(str) + c["m"].astype(str)
    return c[["customer_id", "recency_days", "frequency", "monetary", "rfm"]]
```

## Common mistakes

- Gives 5 to the customers who have been silent the longest
- Uses average ranks: many customers with equal frequency get the same score and groups become uneven

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
