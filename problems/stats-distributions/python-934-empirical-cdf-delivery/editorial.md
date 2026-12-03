## Approach

1. The mean of a boolean column is the share of True values.
2. Empirical CDF at x = share of values ≤ x.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(deliveries):
    g = deliveries.groupby("city")["minutes"]
    out = pd.DataFrame({
        "within_30_pct": g.apply(lambda s: (s <= 30).mean() * 100).round(1),
        "within_45_pct": g.apply(lambda s: (s <= 45).mean() * 100).round(1),
        "within_60_pct": g.apply(lambda s: (s <= 60).mean() * 100).round(1),
    }).reset_index()
    return out.sort_values("city")
```

## Common mistakes

- Uses < instead of ≤, so deliveries exactly on the threshold are left out
- Returns counts instead of percentages

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
