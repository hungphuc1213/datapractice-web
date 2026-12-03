## Approach

1. Aggregate per customer: last order date, number of orders, total amount; sort by `customer_id` so tie-breaking is deterministic.
2. Recency in days = `(ref - last).dt.days`. Frequency has many ties, which is why `rank(method="first")` comes before `qcut`.
3. Invert recency (negative) so recent customers rank high, then join the three scores as text.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(orders):
    ref = orders["order_date"].max() + pd.Timedelta(days=1)
    c = orders.groupby("customer_id").agg(last=("order_date", "max"), frequency=("order_id", "count"), monetary=("amount_usd", "sum")).sort_index()
    c["recency_days"] = (ref - c["last"]).dt.days
    score = lambda x: pd.qcut(x.rank(method="first"), 3, labels=[1, 2, 3]).astype(int)
    c["r_score"] = score(-c["recency_days"])
    c["f_score"] = score(c["frequency"])
    c["m_score"] = score(c["monetary"])
    c["monetary"] = c["monetary"].round(2)
    c["rfm"] = c["r_score"].astype(str) + c["f_score"].astype(str) + c["m_score"].astype(str)
    return c.reset_index()[["customer_id", "recency_days", "frequency", "monetary", "r_score", "f_score", "m_score", "rfm"]]
```

## Common mistakes

- Scores recency without inverting → the most recent customers get 1
- Reference = latest order date instead of the day after → recency off by one

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
