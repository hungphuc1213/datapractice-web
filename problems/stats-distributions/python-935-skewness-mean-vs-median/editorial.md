## Approach

1. A long right tail pulls the mean above the median.
2. `np.select` maps the two conditions to labels with a default.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(orders):
    g = orders.groupby("category")["amount_k"]
    out = pd.DataFrame({"mean_k": g.mean(), "median_k": g.median()}).reset_index()
    ratio = out["mean_k"] / out["median_k"]
    out["shape"] = np.select([ratio > 1.05, ratio < 0.95], ["right-skewed", "left-skewed"], default="symmetric")
    out["mean_k"] = out["mean_k"].round(1)
    out["median_k"] = out["median_k"].round(1)
    return out.sort_values("category")
```

## Common mistakes

- Swaps the labels: mean > median is called left-skewed
- Uses median / mean, which flips the comparison

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
