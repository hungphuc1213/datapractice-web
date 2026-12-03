## Approach

1. `groupby(key).filter(func)` calls `func` with each group's DataFrame and keeps **all rows** of the groups where it returns True.
2. Filter delivered orders first so the threshold counts only them.
3. Here `func` is `lambda g: len(g) >= 5`.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(orders):
    d = orders[orders["status"] == "delivered"]
    kept = d.groupby("seller_id").filter(lambda g: len(g) >= 5)
    return kept[["order_id", "seller_id", "gross_amount"]]
```

## Common mistakes

- Counts all statuses towards the 5 → sellers with many cancellations qualify
- Uses > 5 → sellers with exactly 5 orders are dropped

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
