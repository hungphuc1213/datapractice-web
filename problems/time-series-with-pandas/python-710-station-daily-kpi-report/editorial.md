## Approach

1. Build the station × day grid with `date_range` + `MultiIndex.from_product` + `reindex(fill_value=0)` so every window is exactly 7 calendar days.
2. Apply the rolling sum **per station** with `groupby(...).transform(lambda s: s.rolling(7, min_periods=1).sum())`.
3. `groupby(...)["energy_kwh"].idxmax()` gives the row label of each station's best day; mark those rows, except for stations whose maximum is 0.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(charging_sessions, stations):
    day = charging_sessions["start_time"].dt.normalize()
    energy = charging_sessions.groupby([charging_sessions["station_id"], day])["energy_kwh"].sum()
    days = pd.date_range(day.min(), day.max(), freq="D")
    grid = pd.MultiIndex.from_product([stations["station_id"].sort_values(), days], names=["station_id", "day"])
    d = energy.reindex(grid, fill_value=0).rename("energy_kwh").reset_index()
    d["rolling_7d"] = d.groupby("station_id")["energy_kwh"].transform(lambda s: s.rolling(7, min_periods=1).sum())
    best = d.groupby("station_id")["energy_kwh"].idxmax()
    d["is_best_day"] = d.index.isin(best.values) & (d.groupby("station_id")["energy_kwh"].transform("max") > 0)
    d["energy_kwh"] = d["energy_kwh"].round(2)
    d["rolling_7d"] = d["rolling_7d"].round(2)
    d["date"] = d["day"].dt.strftime("%Y-%m-%d")
    return d[["station_id", "date", "energy_kwh", "rolling_7d", "is_best_day"]]
```

## Common mistakes

- Rolling window without groupby → the first days of a station include the previous station's last days
- No full grid → missing days and the 7-row window spans more than 7 days

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
