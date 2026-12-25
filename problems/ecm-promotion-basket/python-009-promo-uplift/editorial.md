## Approach

1. `dt.dayofweek` gives the weekday.
2. Build a small baseline table per store and weekday, then merge it on the promotion days.
3. Round at the very end.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(daily_sales):
    d = daily_sales.copy()
    d["dow"] = d["sale_date"].dt.dayofweek
    base = d[d["promo"] == "no"].groupby(["store", "dow"])["units"].mean().rename("base").reset_index()
    p = d[d["promo"] == "yes"].merge(base, on=["store", "dow"])
    g = p.groupby("store").agg(promo_units=("units", "sum"), baseline_units=("base", "sum"))
    g["incremental_units"] = g["promo_units"] - g["baseline_units"]
    g["uplift_pct"] = (g["incremental_units"] / g["baseline_units"] * 100).round(2)
    g[["baseline_units", "incremental_units"]] = g[["baseline_units", "incremental_units"]].round(1)
    return g.reset_index().sort_values("store")
```

## Common mistakes

- Uses one average for all weekdays, so the weekend effect is credited to the promotion
- Leaves the promotion days in the baseline
- Divides by the promotion units

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
