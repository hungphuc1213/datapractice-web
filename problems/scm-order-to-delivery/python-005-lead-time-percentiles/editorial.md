## Approach

1. Subtract two dates and read `.dt.days`.
2. `groupby(...)[...].quantile(q)` returns one value per region.
3. A share of time is a ratio of totals.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(shipments):
    s = shipments.dropna(subset=["delivered_date"]).copy()
    s["lead"] = (s["delivered_date"] - s["order_date"]).dt.days
    s["warehouse"] = (s["handover_date"] - s["order_date"]).dt.days
    g = s.groupby("region")
    out = pd.DataFrame({
        "delivered_orders": g.size(),
        "p50_days": g["lead"].quantile(0.5).round(1),
        "p90_days": g["lead"].quantile(0.9).round(1),
        "warehouse_share_pct": (g["warehouse"].sum() / g["lead"].sum() * 100).round(2),
    }).reset_index()
    return out.sort_values(["p90_days", "region"], ascending=[False, True])
```

## Common mistakes

- Uses the mean, which a few very late orders pull up
- Uses the maximum instead of the 90th percentile
- Averages the ratio of each order instead of dividing the totals

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
