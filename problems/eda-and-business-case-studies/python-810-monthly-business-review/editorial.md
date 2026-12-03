## Approach

1. Tag each order with its month and the customer's first month (`transform("min")`).
2. A helper column holding the customer_id only on first-month orders (`where`) lets one named aggregation count new customers with `nunique` (NaN is ignored).
3. Derive returning customers, AOV and growth (`pct_change`) and round.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(customers, orders):
    o = orders.copy()
    o["month"] = o["order_date"].dt.strftime("%Y-%m")
    o["first_month"] = o.groupby("customer_id")["month"].transform("min")
    o["new_id"] = o["customer_id"].where(o["month"] == o["first_month"])
    out = o.groupby("month", as_index=False).agg(revenue=("amount_usd", "sum"), orders=("order_id", "count"),
                                                 customers=("customer_id", "nunique"), new_customers=("new_id", "nunique"))
    out["returning_customers"] = out["customers"] - out["new_customers"]
    out["aov"] = (out["revenue"] / out["orders"]).round(2)
    out["revenue_growth_pct"] = (out["revenue"].pct_change() * 100).round(1)
    out["revenue"] = out["revenue"].round(2)
    return out.sort_values("month")[["month", "revenue", "orders", "customers", "new_customers", "returning_customers", "aov", "revenue_growth_pct"]]
```

## Common mistakes

- Defines new customers by signup month instead of first-order month
- AOV divided by customers instead of orders

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
