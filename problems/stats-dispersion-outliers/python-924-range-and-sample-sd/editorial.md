## Approach

1. `groupby('product')['units']` then `max() - min()`.
2. `std(ddof=1)` divides by n − 1: use it for a sample.
3. With few observations the two SDs differ noticeably; with thousands they are almost equal.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(daily_units):
    g = daily_units.groupby("product")["units"]
    out = pd.DataFrame({
        "range_units": g.max() - g.min(),
        "sample_sd": g.std(ddof=1).round(2),
        "population_sd": g.std(ddof=0).round(2),
    }).reset_index()
    return out.sort_values("product")
```

## Common mistakes

- Uses ddof=0 for the sample SD too
- Computes the range as max − mean

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
