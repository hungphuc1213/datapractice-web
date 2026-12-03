## Approach

1. `Series.describe()` returns count, mean, std, min, 25%, 50%, 75% and max in one Series.
2. Rename the percentile labels, pick them in the required order and round.
3. `rename_axis("stat").reset_index(name="value")` turns the Series into a two-column table.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(orders):
    d = orders["amount_usd"].describe()
    d = d.rename({"25%": "p25", "50%": "median", "75%": "p75"})
    out = d[["count", "mean", "std", "min", "p25", "median", "p75", "max"]].round(2)
    return out.rename_axis("stat").reset_index(name="value")
```

## Common mistakes

- Uses the population std (ddof=0) instead of the sample std
- Reports the mean as the median

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
