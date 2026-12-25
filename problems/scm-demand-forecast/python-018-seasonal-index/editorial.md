## Approach

1. `transform('mean')` puts the average of the group on every row.
2. Average the ratios per quarter.
3. Check: the four indexes add up to 4.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(sales, plan_2026):
    d = sales.copy()
    d["ratio"] = d["units"] / d.groupby(["product", "year"])["units"].transform("mean")
    idx = d.groupby(["product", "quarter"])["ratio"].mean().reset_index(name="index")
    out = idx.merge(plan_2026, on="product")
    out["plan_units"] = (out["annual_units"] / 4 * out["index"]).round(0)
    out["seasonal_index"] = out["index"].round(3)
    return out[["product", "quarter", "seasonal_index", "plan_units"]].sort_values(["product", "quarter"])
```

## Common mistakes

- Uses one average for both years, so the bigger year decides the season
- Multiplies the index by the whole year

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
