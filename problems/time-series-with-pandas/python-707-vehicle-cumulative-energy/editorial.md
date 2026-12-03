## Approach

1. Sort first: cumulative operations follow the current row order.
2. `groupby(...).cumcount()` numbers rows within each group starting at 0, so add 1.
3. `groupby(...)[col].cumsum()` restarts the running total for each vehicle.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(charging_sessions):
    d = charging_sessions.sort_values(["vehicle_id", "start_time"]).copy()
    d["visit_no"] = d.groupby("vehicle_id").cumcount() + 1
    d["cumulative_kwh"] = d.groupby("vehicle_id")["energy_kwh"].cumsum().round(2)
    return d[["session_id", "vehicle_id", "visit_no", "cumulative_kwh"]]
```

## Common mistakes

- cumsum without groupby → the total keeps running across vehicles
- cumcount starts at 0 → visit_no off by one

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
