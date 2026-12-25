## Approach

1. Divide by the workplaces first.
2. Sort and `drop_duplicates("line")` to keep the slowest station.
3. Takt comes from the customer, cycle time from the station.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(stations, demand):
    s = stations.copy()
    s["effective"] = s["cycle_s"] / s["workplaces"]
    b = s.sort_values(["effective", "station"], ascending=[False, True]).drop_duplicates("line").set_index("line")
    d = demand.set_index("line")
    sec = d["available_min"] * 60
    d["takt_s"] = (sec / d["units_per_day"]).round(1)
    d["bottleneck"] = b["station"]
    d["capacity"] = np.floor((sec / b["effective"]).round(6)).astype(int)
    d["missing_units"] = (d["units_per_day"] - d["capacity"]).clip(lower=0)
    return d.reset_index().sort_values("line")[["line", "takt_s", "bottleneck", "capacity", "missing_units"]]
```

## Common mistakes

- Ignores the parallel workplaces and blames the wrong station
- Calculates the capacity with the average of the stations

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
