## Approach

1. Replace 0 passengers by NaN before dividing so the average is NaN instead of inf.
2. `np.select(conditions, choices, default)` returns the choice of the **first** True condition, row by row: order the conditions carefully.
3. Round only the displayed `avg_fare`; compare with the unrounded values.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(flights):
    pax = flights["passengers"].replace(0, np.nan)
    avg = flights["revenue_usd"] / pax
    conditions = [flights["passengers"] == 0, avg < 80, avg <= 150]
    out = flights[["flight_id", "passengers"]].copy()
    out["avg_fare"] = avg.round(2)
    out["fare_tier"] = np.select(conditions, ["No passengers", "Budget", "Standard"], default="Premium")
    return out
```

## Common mistakes

- No 'No passengers' rule → cancelled flights fall into the default 'Premium'
- Checks <= 150 before < 80 → no flight is ever labelled Budget

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
