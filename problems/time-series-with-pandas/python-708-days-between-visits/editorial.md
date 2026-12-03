## Approach

1. Sort by vehicle and time.
2. `groupby("vehicle_id")["start_time"].shift(1)` gives the previous time **within** the vehicle (NaT for the first one).
3. Subtract, convert with `.dt.total_seconds() / 3600` (`.dt.days` would drop the hours) and round.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(charging_sessions):
    d = charging_sessions.sort_values(["vehicle_id", "start_time"]).copy()
    prev = d.groupby("vehicle_id")["start_time"].shift(1)
    d["hours_since_prev"] = ((d["start_time"] - prev).dt.total_seconds() / 3600).round(1)
    return d[["session_id", "vehicle_id", "hours_since_prev"]]
```

## Common mistakes

- shift without groupby → the first session of a vehicle uses another vehicle's time
- Uses .dt.days → drops the hours part of the gap

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
