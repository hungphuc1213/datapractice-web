## Approach

1. Turn the relative MDE into an absolute one: p2 − p1 = p1 × relative_mde.
2. Small baselines and small uplifts need far more users: n grows with 1 / MDE².
3. Round up (`math.ceil`): you cannot recruit a fraction of a user, and rounding down would lose power.

## Reference solution

```python
import numpy as np
import pandas as pd


import math


def solve(experiments):
    rows = []
    for _, r in experiments.iterrows():
        p1 = float(r["baseline_rate"])
        p2 = p1 * (1 + float(r["relative_mde"]))
        n = math.ceil((1.96 + 0.8416) ** 2 * (p1 * (1 - p1) + p2 * (1 - p2)) / (p2 - p1) ** 2)
        rows.append({"experiment": r["experiment"], "n_per_group": n, "total_users": 2 * n,
                     "days_needed": math.ceil(2 * n / int(r["daily_users"]))})
    return pd.DataFrame(rows).sort_values(["days_needed", "experiment"], ascending=[False, True])
```

## Common mistakes

- Uses relative_mde as an absolute difference (MDE = 0.1 instead of p1 × 0.1)
- Computes days from one group only (n_per_group / daily_users)

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
