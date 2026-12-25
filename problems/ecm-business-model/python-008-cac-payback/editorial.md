## Approach

1. Sort by month before `cumsum`.
2. Filter the rows where the cost is covered and take the smallest month.
3. `map` leaves `NaN` for channels that never pay back.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(channels, monthly_margin):
    m = monthly_margin.sort_values(["channel", "month_no"])
    m = m.merge(channels, on="channel")
    m["cum"] = m.groupby("channel")["contribution"].cumsum()
    paid = m[m["cum"] >= m["marketing_cost"]].groupby("channel")["month_no"].min()
    total = m.groupby("channel")["contribution"].sum()
    out = channels.copy()
    out["cac"] = (out["marketing_cost"] / out["new_customers"]).round(0)
    out["ltv_6m"] = (out["channel"].map(total) / out["new_customers"]).round(0)
    out["ltv_to_cac"] = (out["channel"].map(total) / out["marketing_cost"]).round(2)
    out["payback_month"] = out["channel"].map(paid)
    return out[["channel", "cac", "ltv_6m", "ltv_to_cac", "payback_month"]].sort_values("channel")
```

## Common mistakes

- Compares each month alone with the cost
- Accumulates across channels, so later channels start with other channels' money
- Gives the average month as the six-month value

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
