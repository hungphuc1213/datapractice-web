## Approach

1. Start from the forecasts with a left merge and fill missing sales with 0.
2. WAPE uses absolute errors, bias keeps the sign.
3. A forecast is useful only when it beats the naive one.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(forecasts, actuals):
    d = forecasts.merge(actuals, on=["sku", "month"], how="left")
    d["units"] = d["units"].fillna(0)
    d["err"] = d["forecast"] - d["units"]
    d["abs_err"] = d["err"].abs()
    d["abs_naive"] = (d["naive_forecast"] - d["units"]).abs()
    g = d.groupby("sku")[["units", "err", "abs_err", "abs_naive"]].sum()
    out = pd.DataFrame({
        "wape_pct": (g["abs_err"] / g["units"] * 100).round(2),
        "bias_pct": (g["err"] / g["units"] * 100).round(2),
        "naive_wape_pct": (g["abs_naive"] / g["units"] * 100).round(2),
    })
    out["beats_naive"] = np.where(g["abs_err"] < g["abs_naive"], "yes", "no")
    return out.reset_index().sort_values("sku")
```

## Common mistakes

- An inner merge removes the months without sales, where the forecast was most wrong
- Uses absolute errors for the bias, which hides its direction
- Averages the percentage of each month (MAPE): small months weigh too much

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
