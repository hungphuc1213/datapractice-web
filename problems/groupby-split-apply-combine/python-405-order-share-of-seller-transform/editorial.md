## Approach

1. `groupby(...).transform("sum")` returns a Series **as long as the original**, each row holding its group's sum.
2. That is the difference with `agg`, which returns one row per group: with transform you can divide row by row directly.
3. Filter first, then transform, then round the displayed values.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(orders):
    d = orders[orders["status"] == "delivered"].copy()
    total = d.groupby("seller_id")["gross_amount"].transform("sum")
    d["seller_total"] = total.round(2)
    d["share_pct"] = (d["gross_amount"] / total * 100).round(1)
    return d[["order_id", "seller_id", "gross_amount", "seller_total", "share_pct"]]
```

## Common mistakes

- Uses the platform total instead of the seller's total
- Computes the seller total before filtering → cancelled and returned orders inflate it

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
