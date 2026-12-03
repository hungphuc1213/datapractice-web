## Approach

1. `Series.between(17, 20)` is inclusive on both ends by default.
2. Summing a boolean column counts the True values (`count` would count all rows).
3. Left-merge onto `stations` so idle stations stay, fill with 0, and guard the division for stations without sessions.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(charging_sessions, stations):
    d = charging_sessions.assign(is_peak=charging_sessions["start_time"].dt.hour.between(17, 20))
    agg = d.groupby("station_id").agg(sessions=("session_id", "count"), peak_sessions=("is_peak", "sum"))
    out = stations[["station_id", "city"]].merge(agg, on="station_id", how="left")
    out[["sessions", "peak_sessions"]] = out[["sessions", "peak_sessions"]].fillna(0).astype(int)
    out["peak_share_pct"] = np.where(out["sessions"] > 0, out["peak_sessions"] / out["sessions"].replace(0, 1) * 100, 0.0).round(1)
    return out.sort_values(["peak_share_pct", "station_id"], ascending=[False, True])
```

## Common mistakes

- Uses hour < 20 → sessions starting at 20:xx are not peak
- count on the boolean counts every row → share is always 100

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
