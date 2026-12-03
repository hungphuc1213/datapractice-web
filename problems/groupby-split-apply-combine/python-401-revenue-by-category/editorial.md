## Approach

1. Filter delivered orders first.
2. `groupby("category", as_index=False)["gross_amount"].sum()` gives one row per category with `category` as a normal column.
3. Rename, round and sort descending.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(orders):
    delivered = orders[orders["status"] == "delivered"]
    out = delivered.groupby("category", as_index=False)["gross_amount"].sum()
    out = out.rename(columns={"gross_amount": "revenue"})
    out["revenue"] = out["revenue"].round(2)
    return out.sort_values("revenue", ascending=False)
```

## Common mistakes

- Does not filter delivered orders → cancelled and returned orders count as revenue
- Sorts ascending instead of high to low

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
