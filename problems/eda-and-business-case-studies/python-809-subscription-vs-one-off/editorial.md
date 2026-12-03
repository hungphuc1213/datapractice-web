## Approach

1. First build one row per customer; `("is_subscription", "any")` is True if any order is a subscription.
2. Label the segment with `np.where`.
3. Aggregate customers per segment: mean and median of the per-customer columns.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(orders):
    c = orders.groupby("customer_id").agg(orders=("order_id", "count"), spend=("amount_usd", "sum"), sub=("is_subscription", "any"))
    c["segment"] = np.where(c["sub"], "Subscriber", "One-off")
    out = c.groupby("segment", as_index=False).agg(customers=("orders", "size"), avg_orders=("orders", "mean"),
                                                    avg_spend=("spend", "mean"), median_spend=("spend", "median"))
    out[["avg_orders", "avg_spend", "median_spend"]] = out[["avg_orders", "avg_spend", "median_spend"]].round(2)
    return out.sort_values("segment")
```

## Common mistakes

- Segments orders instead of customers → one customer can land in both segments
- Averages order amounts instead of per-customer spend

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
