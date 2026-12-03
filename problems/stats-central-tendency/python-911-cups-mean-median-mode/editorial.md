## Approach

1. Group by `store` and select `cups`.
2. `mean()` and `median()` give the first two measures; `median()` already averages the two middle values.
3. `Series.mode()` returns every most frequent value in ascending order, so `.mode().min()` keeps the smallest on ties.
4. Round the mean, put the group key back as a column and sort by store.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(daily_sales):
    g = daily_sales.groupby("store")["cups"]
    out = pd.DataFrame(
        {
            "mean_cups": g.mean().round(2),
            "median_cups": g.median(),
            "mode_cups": g.agg(lambda s: s.mode().min()),
        }
    ).reset_index()
    return out.sort_values("store")
```

## Common mistakes

- Takes the first value of `value_counts()` as the mode -> on ties it is not the smallest value
- Picks the element at position n // 2 of the sorted values -> wrong median when the number of days is even

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
