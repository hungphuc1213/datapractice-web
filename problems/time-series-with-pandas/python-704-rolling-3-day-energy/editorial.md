## Approach

1. Build a complete daily series with `resample("D").sum()` first: a rolling window counts **rows**, so missing days would stretch it.
2. `rolling(3).mean()` averages each value with the 2 before it; the first 2 results are NaN because the window is incomplete.
3. Round and format.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(charging_sessions):
    daily = (charging_sessions.set_index("start_time")["energy_kwh"].resample("D").sum())

    out = pd.DataFrame({"energy_kwh": daily.round(2), "rolling_3d": daily.rolling(3).mean().round(2)}).reset_index()
    out["date"] = out["start_time"].dt.strftime("%Y-%m-%d")
    return out[["date", "energy_kwh", "rolling_3d"]]
```

## Common mistakes

- groupby skips empty days → the window covers more than 3 calendar days
- min_periods=1 → the first 2 days get a partial average instead of NaN

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
