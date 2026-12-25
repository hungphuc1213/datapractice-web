## Approach

1. Aggregate per SKU first, then sort: the order matters for `cumsum`.
2. Share before the product = cumulative share − own share.
3. `np.where` can be nested for three classes.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(sales):
    g = sales.groupby("sku", as_index=False)["revenue"].sum()
    g = g.sort_values(["revenue", "sku"], ascending=[False, True]).reset_index(drop=True)
    share = g["revenue"] / g["revenue"].sum() * 100
    cum = share.cumsum()
    key = cum - share
    g["cum_share_pct"] = cum.round(2)
    g["abc_class"] = np.where(key < 80, "A", np.where(key < 95, "B", "C"))
    return g
```

## Common mistakes

- Classifies with the cumulative share including the product itself
- Compares each product's own share with the limits, not the cumulative share

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
