## Approach

1. Group by store and aggregate `revenue` with `mean` and `std` (pandas `std` uses n − 1).
2. CV = sd / mean × 100 puts stores of different sizes on the same scale.
3. Round and sort by `cv_pct` ascending.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(daily_revenue):
    g = daily_revenue.groupby("store", as_index=False)["revenue"].agg(mean_revenue="mean", sd_revenue="std")
    g["cv_pct"] = g["sd_revenue"] / g["mean_revenue"] * 100
    return g.round(2).sort_values("cv_pct")
```

## Common mistakes

- Uses the population standard deviation (ddof=0, like `np.std`) instead of the sample one
- Ranks stability by the standard deviation instead of the CV -> big stores always look less stable

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
