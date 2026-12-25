## Approach

1. Sort, then number the contacts with `cumcount` and count them with `transform("size")`.
2. Handle 1 and 2 contacts separately.
3. Check: the revenue column adds up to the orders.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(orders, touches):
    t = touches.sort_values(["order_id", "touched_at"]).merge(orders, on="order_id")
    g = t.groupby("order_id")["channel"]
    n, k = g.transform("size"), g.cumcount()
    w = np.where(n == 1, 1.0, np.where(n == 2, 0.5, np.where((k == 0) | (k == n - 1), 0.4, 0.2 / (n - 2).clip(lower=1))))
    t["revenue"] = t["amount"] * w
    out = t.groupby("channel", as_index=False).agg(touches=("revenue", "size"), revenue=("revenue", "sum"))
    out["share_pct"] = (out["revenue"] / out["revenue"].sum() * 100).round(2)
    out["revenue"] = out["revenue"].round(0)
    return out.sort_values("channel")
```

## Common mistakes

- Forgets to sort by time: first and last contact are random
- Gives 40% + 40% to journeys with two contacts: 20% of the sale is lost
- Gives 20% to every middle contact: long journeys exceed 100%

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
