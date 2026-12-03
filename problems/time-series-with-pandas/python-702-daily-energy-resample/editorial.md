## Approach

1. `resample` needs a DatetimeIndex: `set_index("start_time")`.
2. `resample("D").sum()` creates one bucket per calendar day, filling empty days with 0 for sums.
3. Round, reset the index and format the date.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(charging_sessions):
    daily = (charging_sessions.set_index("start_time")["energy_kwh"].resample("D").sum())

    out = daily.round(2).reset_index()
    out["date"] = out["start_time"].dt.strftime("%Y-%m-%d")
    return out[["date", "energy_kwh"]]
```

## Common mistakes

- groupby on the date → days without sessions are missing
- Uses end_time → sessions crossing midnight land on the next day

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
