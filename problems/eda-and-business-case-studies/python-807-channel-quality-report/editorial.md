## Approach

1. Aggregate spend per customer first, then left-merge onto `customers` so non-buyers stay with NaN spend.
2. `count` on the spend column counts buyers (non-missing), `count` on customer_id counts signups.
3. Derive the ratios from unrounded values, then round and sort.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(customers, orders):
    spend = orders.groupby("customer_id", as_index=False)["amount_usd"].sum()
    c = customers.merge(spend, on="customer_id", how="left")
    out = c.groupby("acquisition_channel", as_index=False).agg(
        signups=("customer_id", "count"), buyers=("amount_usd", "count"), revenue=("amount_usd", "sum"))
    out["conversion_pct"] = (out["buyers"] / out["signups"] * 100).round(1)
    out["revenue_per_signup"] = (out["revenue"] / out["signups"]).round(2)
    out["revenue"] = out["revenue"].round(2)
    return out.sort_values("revenue_per_signup", ascending=False)[["acquisition_channel", "signups", "buyers", "conversion_pct", "revenue", "revenue_per_signup"]]
```

## Common mistakes

- Inner merge → customers without orders vanish, conversion is always 100%
- Left-merges raw orders → repeat buyers count several times as signups

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
