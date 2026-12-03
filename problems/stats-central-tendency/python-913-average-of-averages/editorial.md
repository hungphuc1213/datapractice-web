## Approach

1. Rebuild each store's revenue: `orders × aov`.
2. Region AOV = sum of revenue / sum of orders: every order counts once, so big stores weigh more.
3. The mean of store AOVs gives every store the same weight, whatever its size: that is the manager's mistake.
4. Compute the gap from the unrounded values, then round each column.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(store_month):
    df = store_month.assign(revenue=store_month["orders"] * store_month["aov"])
    g = df.groupby("region")
    true_aov = g["revenue"].sum() / g["orders"].sum()
    naive = g["aov"].mean()
    out = pd.DataFrame({
        "true_aov": true_aov.round(0),
        "naive_aov": naive.round(0),
        "gap_pct": ((naive - true_aov) / true_aov * 100).round(2),
    }).reset_index()
    return out.sort_values("region")
```

## Common mistakes

- Weights each store's AOV by its revenue instead of its orders
- Divides the gap by the naive AOV instead of the true AOV

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
