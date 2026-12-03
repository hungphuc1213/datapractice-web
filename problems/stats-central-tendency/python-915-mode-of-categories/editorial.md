## Approach

1. `Series.mode()` returns every most frequent value, sorted; `.min()` keeps the alphabetically first.
2. Share of the mode = mean of the boolean `payment == top`.
3. Median for an ordinal 1-5 scale.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(orders):
    rows = []
    for region, g in orders.groupby("region"):
        top = g["payment"].mode().min()   # most frequent; ties -> alphabetically first
        rows.append({
            "region": region,
            "top_payment": top,
            "top_share_pct": round((g["payment"] == top).mean() * 100, 1),
            "median_rating": float(g["rating"].median()),
        })
    return pd.DataFrame(rows).sort_values("region")
```

## Common mistakes

- Breaks ties with the alphabetically last method
- Reports the mean rating instead of the median

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
