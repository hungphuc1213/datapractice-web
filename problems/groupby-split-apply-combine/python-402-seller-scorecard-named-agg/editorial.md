## Approach

1. Named aggregation: `.agg(new_name=("column", "function"), ...)` builds several output columns with your own names in one call.
2. `"nunique"` counts distinct values; `"count"` counts all non-missing values.
3. Round the mean afterwards.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(orders):
    out = orders.groupby("seller_id", as_index=False).agg(
        orders=("order_id", "count"),
        customers=("customer_id", "nunique"),
        avg_items=("items", "mean"),
        max_order=("gross_amount", "max"),
    )
    out["avg_items"] = out["avg_items"].round(2)
    return out
```

## Common mistakes

- Counts customers with count → repeat customers counted several times
- Sums items instead of averaging

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
