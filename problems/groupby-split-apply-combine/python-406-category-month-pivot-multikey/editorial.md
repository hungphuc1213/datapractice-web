## Approach

1. `dt.strftime("%Y-%m")` formats a date column as year-month text.
2. A missing discount means 0, so use `fillna(0)` before subtracting: `x - NaN` is NaN, and `sum()` skips NaN without warning.
3. `groupby(["category", "month"], as_index=False)` groups by both keys and keeps them as columns.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(orders):
    d = orders[orders["status"] == "delivered"].copy()
    d["month"] = d["order_date"].dt.strftime("%Y-%m")
    d["net"] = d["gross_amount"] - d["discount"].fillna(0)
    out = d.groupby(["category", "month"], as_index=False)["net"].sum().rename(columns={"net": "net_revenue"})
    out["net_revenue"] = out["net_revenue"].round(2)
    return out.sort_values(["category", "month"])
```

## Common mistakes

- No fillna(0) → orders without voucher become NaN and sum() silently drops them
- Forgets to subtract the discount

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
