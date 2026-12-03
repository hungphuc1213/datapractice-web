## Approach

1. `g.size()` counts rows in each group, missing values included.
2. `g["discount"].count()` counts only non-missing discounts.
3. Put both Series in one DataFrame, `reset_index()`, then compute the rate.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(orders):
    g = orders.groupby("category")
    out = pd.DataFrame({"orders": g.size(), "voucher_orders": g["discount"].count()}).reset_index()
    out["voucher_rate_pct"] = (out["voucher_orders"] / out["orders"] * 100).round(1)
    return out
```

## Common mistakes

- Uses count on discount for all orders → NaN rows vanish, every rate is 100
- Uses size for voucher orders → NaN discounts are counted too

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
