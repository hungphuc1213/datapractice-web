## Approach

1. Aggregate revenue per seller and category first.
2. `groupby("seller_id")["gross_amount"].idxmax()` returns, per seller, the **row label** of the maximum; `rev.loc[...]` fetches those whole rows, so category and revenue stay together.
3. `idxmax` returns the first maximum it meets: sorting by category beforehand makes ties go to the alphabetically first category. Then map the seller name.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(orders, sellers):
    d = orders[orders["status"] == "delivered"]
    rev = d.groupby(["seller_id", "category"], as_index=False)["gross_amount"].sum()
    rev = rev.sort_values(["seller_id", "category"])
    best = rev.loc[rev.groupby("seller_id")["gross_amount"].idxmax()]
    best = best.rename(columns={"category": "top_category", "gross_amount": "revenue"})
    best["revenue"] = best["revenue"].round(2)
    best["seller_name"] = best["seller_id"].map(sellers.set_index("seller_id")["seller_name"])
    return best[["seller_id", "seller_name", "top_category", "revenue"]].sort_values("seller_id")
```

## Common mistakes

- Picks the category with the most orders instead of the most revenue
- Takes max of category and max of revenue separately → the category does not belong to the revenue

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
