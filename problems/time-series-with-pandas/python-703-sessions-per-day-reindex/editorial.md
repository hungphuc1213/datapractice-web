## Approach

1. `dt.normalize()` sets the time to midnight, keeping the date as a datetime.
2. Count per (station, day), then build the complete grid with `pd.date_range` and `pd.MultiIndex.from_product`.
3. `reindex(grid, fill_value=0)` adds the missing pairs with 0.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(charging_sessions, stations):
    day = charging_sessions["start_time"].dt.normalize()
    counts = charging_sessions.groupby([charging_sessions["station_id"], day]).size()
    days = pd.date_range(day.min(), day.max(), freq="D")
    grid = pd.MultiIndex.from_product([stations["station_id"].sort_values(), days], names=["station_id", "start_time"])
    out = counts.reindex(grid, fill_value=0).rename("sessions").reset_index()
    out["date"] = out["start_time"].dt.strftime("%Y-%m-%d")
    return out[["station_id", "date", "sessions"]]
```

## Common mistakes

- No reindex → zero days are missing from the grid
- Takes stations from the sessions → a station with no session is missing

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
