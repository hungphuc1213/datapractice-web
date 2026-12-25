## Approach

1. Filter by age first, then keep the last contact per customer.
2. `map` returns NaN for customers without a contact.
3. Search and e-mail happen late, video early: watch who gains.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(orders, touches):
    m = orders.merge(touches, on="customer_id", how="left")
    age = m["ordered_at"] - m["touched_at"]
    res = {}
    for name, days in (("orders_7d", 7), ("orders_30d", 30)):
        last = m[age <= pd.Timedelta(days=days)].sort_values("touched_at").drop_duplicates("customer_id", keep="last")
        ch = orders["customer_id"].map(last.set_index("customer_id")["channel"]).fillna("Direct")
        res[name] = ch.value_counts()
    out = pd.DataFrame(res).fillna(0).astype(int).rename_axis("channel").reset_index()
    out["change"] = out["orders_30d"] - out["orders_7d"]
    return out.sort_values("channel")
```

## Common mistakes

- Loses the orders without a contact
- Takes the first contact in the window instead of the last
- Counts every contact, so an order is counted several times

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
