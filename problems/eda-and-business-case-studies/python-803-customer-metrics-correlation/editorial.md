## Approach

1. Aggregate to one row per customer with named aggregation.
2. `DataFrame.corr()` computes pairwise Pearson correlations of the numeric columns.
3. Round and move the row labels into a `metric` column.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(orders):
    c = orders.groupby("customer_id").agg(orders=("order_id", "count"), avg_amount=("amount_usd", "mean"), total_spend=("amount_usd", "sum"))
    m = c.corr().round(3)
    return m.rename_axis("metric").reset_index()
```

## Common mistakes

- Spearman instead of Pearson
- Correlates at order level instead of customer level

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
