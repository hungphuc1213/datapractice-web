## Approach

1. `drop_duplicates()` gives one row per order and product.
2. Merge the table with itself on `order_id` and keep `product_a` < `product_b`.
3. Lift compares the real share of the pair with the share expected if both products were independent.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(order_items):
    items = order_items.drop_duplicates()
    n = items["order_id"].nunique()
    orders = items.groupby("product")["order_id"].nunique()
    pairs = items.merge(items, on="order_id", suffixes=("_a", "_b"))
    pairs = pairs[pairs["product_a"] < pairs["product_b"]]
    out = pairs.groupby(["product_a", "product_b"]).size().reset_index(name="orders_together")
    out = out[out["orders_together"] >= 3]
    p_ab = out["orders_together"] / n
    a = out["product_a"].map(orders)
    b = out["product_b"].map(orders)
    out["confidence_pct"] = (out["orders_together"] / a * 100).round(2)
    out["lift"] = (p_ab / ((a / n) * (b / n))).round(3)
    return out.sort_values(["lift", "product_a", "product_b"], ascending=[False, True, True])
```

## Common mistakes

- Keeps duplicated lines, so one order counts as several pairs
- Divides by P(a) only: that is the confidence, not the lift

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
