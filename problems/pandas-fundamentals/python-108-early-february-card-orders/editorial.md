## Approach

1. `order_date` is a datetime column, so it can be compared with date strings.
2. `Series.between(a, b)` includes both ends by default.
3. Combine the three conditions with `&` and sort with `sort_values(["order_date", "order_id"])`.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(orders):
    m = (orders["order_date"].between("2026-02-01", "2026-02-14")
         & (orders["quantity"] >= 2)
         & orders["payment_method"].isin(["card", "mobile"]))
    out = orders.loc[m, ["order_id", "order_date", "store_id", "quantity", "payment_method"]]
    return out.sort_values(["order_date", "order_id"])
```

## Common mistakes

- Uses < 2026-02-14 → the last day is lost
- quantity > 2 → 2-cup orders are dropped
- Forgets the payment filter → cash orders appear

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
