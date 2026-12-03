## Approach

1. Estimate mean and SD per store, merge the targets.
2. Standardise: z = (target − mean) / sd.
3. Upper tail of the standard normal: 0.5 · erfc(z / √2).

## Reference solution

```python
import numpy as np
import pandas as pd


import math


def solve(daily_revenue, targets):
    g = daily_revenue.groupby("store")["revenue_m"].agg(mean_m="mean", sd_m="std").reset_index()
    out = g.merge(targets, on="store")
    z = (out["target_m"] - out["mean_m"]) / out["sd_m"]
    out["p_hit_target"] = [0.5 * math.erfc(v / math.sqrt(2)) for v in z]   # P(X > target)
    out["mean_m"] = out["mean_m"].round(2)
    out["sd_m"] = out["sd_m"].round(2)
    out["p_hit_target"] = out["p_hit_target"].round(3)
    return out[["store", "mean_m", "sd_m", "target_m", "p_hit_target"]].sort_values("store")
```

## Common mistakes

- Returns P(X < target) instead of P(X > target)
- Forgets the √2 in erfc(z / √2)

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
