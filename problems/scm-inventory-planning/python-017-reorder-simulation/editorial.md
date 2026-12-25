## Approach

1. A loop is fine here: today's stock depends on yesterday's.
2. Keep the orders on the way in a dictionary {arrival day: units}.
3. Test one product by hand for five days before trusting the result.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(demand, policy):
    rows = []
    for p in policy.itertuples():
        d = demand[demand["sku"] == p.sku].sort_values("day_no")
        stock, coming, orders, lost, out, closing = p.opening_stock, {}, 0, 0, 0, []
        for x in d.itertuples():
            stock += coming.pop(x.day_no, 0)
            sold = min(stock, x.units)
            stock -= sold
            if x.units > sold:
                out += 1
                lost += x.units - sold
            if stock + sum(coming.values()) <= p.reorder_point:
                orders += 1
                coming[x.day_no + p.lead_time_days] = coming.get(x.day_no + p.lead_time_days, 0) + p.order_quantity
            closing.append(stock)
        rows.append((p.sku, orders, out, lost, round((1 - lost / d["units"].sum()) * 100, 2), round(sum(closing) / len(closing), 1)))
    return pd.DataFrame(rows, columns=["sku", "orders", "stockout_days", "lost_units", "fill_rate_pct", "average_stock"]).sort_values("sku")
```

## Common mistakes

- Looks only at the shelf and orders again every evening
- Receives an order the next morning, whatever the lead time

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
