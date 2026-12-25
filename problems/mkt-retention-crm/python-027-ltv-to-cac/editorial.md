## Approach

1. `nunique` counts customers.
2. Work on the index `channel`, then pandas aligns everything.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(channel_cost, orders):
    g = orders.groupby("channel")
    out = channel_cost.copy().set_index("channel")
    n = g["customer_id"].nunique()
    out["customers"] = n
    out["cac"] = (out["acquisition_cost"] / n).round(0)
    out["ltv_12m"] = (g["contribution"].sum() / n).round(0)
    out["ltv_to_cac"] = (g["contribution"].sum() / out["acquisition_cost"]).round(2)
    first = orders[orders["month_no"] <= 1].groupby("channel")["contribution"].sum()
    out["paid_by_first_order"] = np.where(first.reindex(out.index) >= out["acquisition_cost"], "yes", "no")
    return out.reset_index().sort_values("channel")[["channel", "customers", "cac", "ltv_12m", "ltv_to_cac", "paid_by_first_order"]]
```

## Common mistakes

- Divides by orders instead of customers: CAC and LTV both become too small
- Takes only the first month as the value of the customer

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
