## Approach

1. Map the tier onto every order, keeping all statuses (the cancel rate needs them).
2. Prepare helper columns: a boolean `is_cancelled` (its mean is the cancel share) and a net amount that is 0 for non-delivered orders.
3. One named aggregation per tier, then derive `net_per_seller` from the unrounded total and round everything at the end.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(orders, sellers):
    d = orders.copy()
    d["tier"] = d["seller_id"].map(sellers.set_index("seller_id")["tier"])
    d["is_cancelled"] = d["status"] == "cancelled"
    d["delivered_net"] = np.where(d["status"] == "delivered", d["gross_amount"] - d["discount"].fillna(0), 0.0)
    out = d.groupby("tier", as_index=False).agg(
        sellers=("seller_id", "nunique"), orders=("order_id", "count"),
        cancel_rate_pct=("is_cancelled", "mean"), delivered_net=("delivered_net", "sum"))
    out["net_per_seller"] = (out["delivered_net"] / out["sellers"]).round(2)
    out["cancel_rate_pct"] = (out["cancel_rate_pct"] * 100).round(1)
    out["delivered_net"] = out["delivered_net"].round(2)
    return out.sort_values("net_per_seller", ascending=False)
```

## Common mistakes

- Filters delivered orders first → cancel rate is always 0 and order counts shrink
- Counts every seller of the tier, including those without orders

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
