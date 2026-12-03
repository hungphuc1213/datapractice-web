## Approach

1. `groupby('store')['revenue_m'].transform('mean')` puts the store mean on every row; same for `'std'`.
2. Filter |z| > 2, then label the direction with `np.where`.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(daily_revenue):
    df = daily_revenue.copy()
    g = df.groupby("store")["revenue_m"]
    df["z"] = (df["revenue_m"] - g.transform("mean")) / g.transform("std")
    out = df[df["z"].abs() > 2].copy()
    out["z"] = out["z"].round(2)
    out["direction"] = np.where(out["z"] > 0, "high", "low")
    return out[["store", "date", "revenue_m", "z", "direction"]].sort_values(["store", "date"])
```

## Common mistakes

- Uses the mean and SD of all stores together
- Uses |z| > 3, so most unusual days are missed

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
