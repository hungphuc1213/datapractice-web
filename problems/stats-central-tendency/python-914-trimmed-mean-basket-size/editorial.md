## Approach

1. Group by store and sort each group's values.
2. k = int(n × 0.1); keep `s.iloc[k : n - k]`.
3. The trimmed mean sits between mean and median: robust, but still uses 80% of the orders.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(orders):
    rows = []
    for store, s in orders.groupby("store")["basket_k"]:
        s = s.sort_values()
        k = int(len(s) * 0.1)
        rows.append({
            "store": store,
            "mean_k": round(s.mean(), 1),
            "median_k": round(s.median(), 1),
            "trimmed_mean_k": round(s.iloc[k : len(s) - k].mean(), 1),
        })
    return pd.DataFrame(rows).sort_values("store")
```

## Common mistakes

- Drops the largest values only, not both ends
- Rounds k instead of truncating it (int)

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
