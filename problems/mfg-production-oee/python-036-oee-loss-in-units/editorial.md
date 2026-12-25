## Approach

1. Calculate the losses per shift, then sum.
2. `idxmax(axis=1)` returns the column with the largest value.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(shifts):
    s = shifts.copy()
    s["possible"] = s["planned_min"] / s["ideal_cycle_min"]
    s["down"] = (s["planned_min"] - s["run_min"]) / s["ideal_cycle_min"]
    s["speed"] = s["run_min"] / s["ideal_cycle_min"] - s["total_units"]
    s["quality"] = s["total_units"] - s["good_units"]
    g = s.groupby("line")[["possible", "down", "speed", "quality", "good_units"]].sum()
    g["oee_pct"] = (g["good_units"] / g["possible"] * 100).round(1)
    g["biggest_loss"] = g[["down", "speed", "quality"]].idxmax(axis=1).map({"down": "Downtime", "speed": "Speed", "quality": "Quality"})
    g = g.rename(columns={"down": "lost_downtime", "speed": "lost_speed", "quality": "lost_quality"}).round({"possible": 0, "lost_downtime": 0, "lost_speed": 0})
    return g.reset_index().sort_values("line")[["line", "possible", "lost_downtime", "lost_speed", "lost_quality", "oee_pct", "biggest_loss"]]
```

## Common mistakes

- Treats lost minutes as lost units, whatever the cycle time
- Compares the output with the planned time, so downtime is counted twice

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
