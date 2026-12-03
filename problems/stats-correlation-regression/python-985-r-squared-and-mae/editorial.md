## Approach

1. `np.polyfit(x, y, 1)` returns [slope, intercept].
2. R² compares the residual error with the error of always predicting the mean.
3. MAE is in the metric's own unit: easy to explain to the business.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(campaigns):
    rows = []
    for region, g in campaigns.groupby("region"):
        slope, intercept = np.polyfit(g["budget_m"], g["revenue_m"], 1)
        pred = intercept + slope * g["budget_m"]
        res = g["revenue_m"] - pred
        ss_res = (res ** 2).sum()
        ss_tot = ((g["revenue_m"] - g["revenue_m"].mean()) ** 2).sum()
        rows.append({"region": region, "slope": round(slope, 3), "intercept": round(intercept, 2),
                     "r_squared": round(1 - ss_res / ss_tot, 3), "mae": round(res.abs().mean(), 2)})
    return pd.DataFrame(rows).sort_values("region")
```

## Common mistakes

- Reports Pearson r instead of R²
- Reports the mean squared error as the MAE

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
