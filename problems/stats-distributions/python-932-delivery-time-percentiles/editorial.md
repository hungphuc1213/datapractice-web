## Approach

1. Group by city and select `minutes`.
2. `size()` counts orders; `quantile(0.5)`, `quantile(0.9)`, `quantile(0.99)` give the percentiles per city.
3. Round the percentile columns to 1 decimal and sort by city.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(deliveries):
    g = deliveries.groupby("city")["minutes"]
    out = pd.DataFrame(
        {
            "orders": g.size(),
            "p50": g.quantile(0.5),
            "p90": g.quantile(0.9),
            "p99": g.quantile(0.99),
        }
    ).reset_index()
    out[["p50", "p90", "p99"]] = out[["p50", "p90", "p99"]].round(1)
    return out.sort_values("city")
```

## Common mistakes

- Uses `interpolation='lower'` (nearest rank below) instead of the default linear interpolation
- Computes the percentiles on all orders and repeats them for every city

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
