## Approach

1. Revenue of a month = `orders × aov`; add it as a column.
2. Group by channel: mean of `aov`, sum of revenue, sum of orders.
3. Weighted AOV = summed revenue / summed orders, so a busy month weighs more than a quiet one.
4. Round both averages and sort by `weighted_aov` descending.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(channel_months):
    df = channel_months.assign(revenue=channel_months["orders"] * channel_months["aov"])
    g = df.groupby("channel", as_index=False).agg(
        simple_avg_aov=("aov", "mean"), revenue=("revenue", "sum"), orders=("orders", "sum")
    )
    g["weighted_aov"] = g["revenue"] / g["orders"]
    out = g[["channel", "simple_avg_aov", "weighted_aov"]].round(2)
    return out.sort_values("weighted_aov", ascending=False)
```

## Common mistakes

- Uses the plain average of monthly AOVs as the weighted AOV -> months with few orders count as much as busy months
- Divides total revenue by the number of months instead of the number of orders

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
