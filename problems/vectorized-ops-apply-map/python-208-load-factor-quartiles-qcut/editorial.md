## Approach

1. Filter operated flights and sort by `flight_id` so ties are broken in a known order.
2. `pd.qcut(values, 4)` makes 4 groups with the same number of rows; on values with ties it may fail or produce uneven groups, so rank them first with `rank(method='first')` (unique ranks).
3. Round the displayed load factor after the quartiles are computed, and convert the labels to text.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(flights):
    op = flights[flights["passengers"] > 0].sort_values("flight_id").copy()
    lf = op["passengers"] / op["seats"]
    op["quartile"] = pd.qcut(lf.rank(method="first"), 4, labels=["Q1", "Q2", "Q3", "Q4"]).astype(str)
    op["load_factor"] = lf.round(3)
    return op[["flight_id", "load_factor", "quartile"]]
```

## Common mistakes

- Keeps cancelled flights → they fill Q1 and shift every boundary
- Uses cut (equal-width ranges) instead of qcut (equal-size groups)
- Labels reversed → the fullest flights are called Q1

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
