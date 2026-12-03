## Approach

1. `groupby("seller_id")["status"].value_counts(normalize=True)` gives shares within each seller (a Series with a two-level index).
2. `unstack(fill_value=0)` turns statuses into columns and puts 0 where a seller has none.
3. Fix the column order with `reindex(columns=...)`, multiply by 100, round and rename.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(orders):
    share = orders.groupby("seller_id")["status"].value_counts(normalize=True).unstack(fill_value=0) * 100
    share = share.reindex(columns=["delivered", "cancelled", "returned"], fill_value=0).round(1)
    share.columns = [f"{c}_pct" for c in share.columns]
    return share.reset_index()
```

## Common mistakes

- value_counts without normalize → counts instead of percentages
- Divides by all orders of the platform instead of the seller's own orders
- No fill_value → a status the seller never had is NaN instead of 0

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
