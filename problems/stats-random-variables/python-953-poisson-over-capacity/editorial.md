## Approach

1. Overload means more orders than capacity: P(X > c) = 1 − P(X ≤ c).
2. `range(c + 1)` includes c itself.
3. Multiply the hourly probability by the number of opening hours to get an expected count.

## Reference solution

```python
import numpy as np
import pandas as pd


import math


def solve(kitchens):
    rows = []
    for _, r in kitchens.iterrows():
        lam, c = float(r["avg_orders_per_hour"]), int(r["capacity_per_hour"])
        p = 1 - sum(math.exp(-lam) * lam ** i / math.factorial(i) for i in range(c + 1))
        rows.append({"kitchen": r["kitchen"], "p_overload": round(p, 4), "overloaded_hours_per_week": round(p * 84, 1)})
    return pd.DataFrame(rows).sort_values(["p_overload", "kitchen"], ascending=[False, True])
```

## Common mistakes

- Computes P(X ≥ capacity): a kitchen that receives exactly its capacity is not overloaded
- Multiplies by 12 (one day) instead of 84 hours per week

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
