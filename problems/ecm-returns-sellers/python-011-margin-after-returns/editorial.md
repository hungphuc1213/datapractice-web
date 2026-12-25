## Approach

1. Left merge: items without a return get `NaN`.
2. Write one formula for kept items and one for returned items, then choose with `np.where`.
3. Divide by all items sold.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(order_items, returns):
    d = order_items.merge(returns, on="item_id", how="left")
    back = d["resellable"].notna()
    d["gross"] = d["price"] - d["unit_cost"] - d["shipping_cost"]
    lost_goods = d["unit_cost"].where(d["resellable"] == "no", 0)
    d["net"] = np.where(back, -d["shipping_cost"] - d["return_cost"] - lost_goods, d["gross"])
    d["back"] = back.astype(int)
    g = d.groupby("product").agg(items=("item_id", "count"), return_rate_pct=("back", "mean"), margin_before=("gross", "sum"), margin_after=("net", "sum"))
    g["return_rate_pct"] = (g["return_rate_pct"] * 100).round(2)
    g["margin_after"] = g["margin_after"].astype("int64")
    g["profit_per_item"] = (g["margin_after"] / g["items"]).round(0)
    return g.reset_index().sort_values(["profit_per_item", "product"])
```

## Common mistakes

- Writes off every returned item, even the ones back on the shelf
- Forgets the cost of the way back
- An inner merge keeps only the returned items

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
