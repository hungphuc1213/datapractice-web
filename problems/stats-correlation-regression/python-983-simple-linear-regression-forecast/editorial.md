## Approach

1. Least squares slope = cov(x, y) / var(x); pandas `cov` and `var` both use n − 1, so the ratio is exact.
2. The line passes through (mean x, mean y), which gives the intercept.
3. In simple regression r² equals the squared Pearson correlation.
4. Forecast with the unrounded coefficients, then round.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(monthly, plan):
    x, y = monthly["budget"], monthly["revenue"]
    slope = x.cov(y) / x.var()
    intercept = y.mean() - slope * x.mean()
    r2 = x.corr(y) ** 2
    forecast = intercept + slope * plan["next_budget"].iloc[0]
    return pd.DataFrame(
        {
            "slope": [round(slope, 4)],
            "intercept": [round(intercept, 2)],
            "r_squared": [round(r2, 4)],
            "forecast": [round(forecast, 2)],
        }
    )
```

## Common mistakes

- Regresses budget on revenue (x and y swapped) -> the slope answers a different question
- Uses the correlation r as the slope -> forgets to rescale by sd(y) / sd(x)

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
