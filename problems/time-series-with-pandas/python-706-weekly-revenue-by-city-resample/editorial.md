## Approach

1. `dt.to_period("W-SUN")` assigns each timestamp to the week ending on Sunday; `.dt.start_time` gives that week's Monday.
2. (Equivalent: `dt.normalize() - pd.to_timedelta(dt.dayofweek, unit="D")`, Monday = 0.)
3. Group by city and week with named aggregation, round and format.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(charging_sessions, stations):
    d = charging_sessions.copy()
    d["city"] = d["station_id"].map(stations.set_index("station_id")["city"])
    d["week_start"] = d["start_time"].dt.to_period("W-SUN").dt.start_time
    out = d.groupby(["city", "week_start"], as_index=False).agg(sessions=("session_id", "count"), revenue=("cost_usd", "sum"))
    out["revenue"] = out["revenue"].round(2)
    out["week_start"] = out["week_start"].dt.strftime("%Y-%m-%d")
    return out.sort_values(["city", "week_start"])
```

## Common mistakes

- Weeks start on Sunday (W-SAT) instead of Monday
- Off-by-one in the Monday arithmetic → labels the Sunday before

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
