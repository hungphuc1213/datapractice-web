## Approach

1. Sort by month before `rolling(3)`.
2. `dt.days_in_month` gives 28, 30 or 31.
3. Divide the balance by the revenue per day.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(months):
    d = months.sort_values("month").reset_index(drop=True)
    days = d["month"].dt.days_in_month
    per_day = d["net_revenue"].rolling(3).sum() / days.rolling(3).sum()
    d["days_in_ar"] = (d["receivables_end"] / per_day).round(1)
    d["collection_pct"] = (d["cash_collected"].cumsum() / d["net_revenue"].cumsum() * 100).round(1)
    raw = d["receivables_end"] / per_day
    d["trend"] = np.select([raw.diff().isna(), raw.diff() > 0], ["", "slower"], "faster")
    return d[["month", "days_in_ar", "collection_pct", "trend"]]
```

## Common mistakes

- Rolls over unsorted months
- Uses the revenue of this month only: one strong month hides slow payers

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
