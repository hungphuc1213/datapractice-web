## Approach

1. Filter delivered orders.
2. `transform("mean")` puts each category's average on every row of that category.
3. Compare row by row, keep the bigger ones and sort with mixed directions using `ascending=[True, False, True]`.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(orders):
    d = orders[orders["status"] == "delivered"].copy()
    avg = d.groupby("category")["gross_amount"].transform("mean")
    d["category_avg"] = avg.round(2)
    out = d[d["gross_amount"] > avg]
    return out.sort_values(["category", "gross_amount", "order_id"], ascending=[True, False, True])[["order_id", "category", "gross_amount", "category_avg"]]
```

## Common mistakes

- Compares with the overall average → Electronics orders always win
- Computes the average on all statuses before filtering

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
