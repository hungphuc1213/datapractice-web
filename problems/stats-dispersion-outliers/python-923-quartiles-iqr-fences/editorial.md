## Approach

1. Loop over the city groups (or use `groupby().quantile`).
2. `Series.quantile(0.25)` / `(0.75)` give Q1 and Q3.
3. Fences = Q1 − 1.5 IQR and Q3 + 1.5 IQR; compare with strict `<` / `>`.
4. Round only when you write the row.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(deliveries):
    rows = []
    for city, s in deliveries.groupby("city")["minutes"]:
        q1, q3 = s.quantile(0.25), s.quantile(0.75)
        iqr = q3 - q1
        lo, hi = q1 - 1.5 * iqr, q3 + 1.5 * iqr
        rows.append({"city": city, "q1": round(q1, 2), "q3": round(q3, 2), "iqr": round(iqr, 2),
                     "lower_fence": round(lo, 2), "upper_fence": round(hi, 2),
                     "outliers": int(((s < lo) | (s > hi)).sum())})
    return pd.DataFrame(rows).sort_values("city")
```

## Common mistakes

- Uses 3 × IQR (the 'extreme outlier' fence) instead of 1.5 × IQR
- Takes quartiles with interpolation='lower' (an actual data value) instead of the default

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
