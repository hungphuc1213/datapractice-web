## Approach

1. Cumulative receipts (oldest first) − units sold = units left up to this receipt.
2. Clip that number between 0 and the size of the receipt.
3. Spread the remaining units over the age buckets, then sum per product.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(receipts, sales):
    r = receipts.sort_values(["sku", "received_date"], ascending=[True, True]).merge(sales, on="sku")
    r["cum"] = r.groupby("sku")["units"].cumsum()
    r["left"] = (r["cum"] - r["units_sold"]).clip(lower=0)
    r["left"] = np.minimum(r["left"], r["units"])
    age = (pd.Timestamp("2026-06-30") - r["received_date"]).dt.days
    r["d0"] = r["left"].where(age <= 60, 0)
    r["d61"] = r["left"].where((age > 60) & (age <= 120), 0)
    r["d121"] = r["left"].where(age > 120, 0)
    g = r.groupby("sku")[["left", "d0", "d61", "d121"]].sum()
    g.columns = ["stock_units", "age_0_60", "age_61_120", "age_over_120"]
    g["old_stock_pct"] = (g["age_over_120"] / g["stock_units"].replace(0, np.nan) * 100).round(2)
    return g.reset_index().sort_values("sku")
```

## Common mistakes

- Consumes the newest receipts first (LIFO)
- Ages everything that was received, sold or not

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
