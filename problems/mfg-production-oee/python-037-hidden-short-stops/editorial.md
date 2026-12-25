## Approach

1. Sort, then `diff` inside each machine.
2. The first unit of a machine has no gap.
3. `where` keeps the lost time only for stops.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(unit_log):
    d = unit_log.sort_values(["machine", "finished_at"])
    gap = d.groupby("machine")["finished_at"].diff().dt.total_seconds()
    d["short"] = (gap > 120) & (gap <= 300)
    d["long"] = gap > 300
    d["short_s"] = (gap - 60).where(d["short"], 0)
    d["long_s"] = (gap - 60).where(d["long"], 0)
    g = d.groupby("machine").agg(units=("short", "size"), short_stops=("short", "sum"), short_min=("short_s", "sum"), long_stops=("long", "sum"), long_min=("long_s", "sum"))
    g[["short_min", "long_min"]] = (g[["short_min", "long_min"]] / 60).round(1)
    return g.reset_index().sort_values("machine")
```

## Common mistakes

- Calculates the gap without separating the machines
- Counts the normal cycle as lost time too
- Takes a gap of exactly 120 seconds as a stop

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
