## Approach

1. `np.busday_count(start, end, holidays=…)` counts the working days.
2. It needs dates of type `datetime64[D]`: use `.values.astype('datetime64[D]')`.
3. Merge the limit of each service, then compare.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(shipments, holidays, sla):
    d = shipments.merge(sla, on="service")
    a, b = d["pickup_date"].values.astype("datetime64[D]"), d["delivered_date"].values.astype("datetime64[D]")
    d["days"] = np.busday_count(a, b, holidays=holidays["holiday"].values.astype("datetime64[D]"))
    d["ok"] = d["days"] <= d["max_days"]
    g = d.groupby("service").agg(shipments=("shipment_id", "count"), avg_working_days=("days", "mean"), on_time=("ok", "sum")).reset_index()
    g["avg_working_days"] = g["avg_working_days"].round(2)
    g["sla_pct"] = (g["on_time"] / g["shipments"] * 100).round(2)
    return g.sort_values("service")
```

## Common mistakes

- Counts weekends and holidays
- Removes weekends but forgets the holidays
- Requires fewer days than the limit

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
