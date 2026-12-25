## Approach

1. Sort by `step_no`, then `cumsum`.
2. `map` with `value_counts` brings the number of frames.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(stations, scrapped):
    s = stations.sort_values("step_no").copy()
    s["cost_per_frame"] = (s["material_cost"] + s["work_cost"]).cumsum()
    n = scrapped["station"].value_counts()
    s["frames"] = s["station"].map(n).fillna(0).astype(int)
    s["scrap_cost"] = s["frames"] * s["cost_per_frame"]
    s["cost_share_pct"] = (s["scrap_cost"] / s["scrap_cost"].sum() * 100).round(1)
    return s[["station", "frames", "cost_per_frame", "scrap_cost", "cost_share_pct"]]
```

## Common mistakes

- Counts only the cost added by the station itself
- Forgets the work that went into the frame
- Accumulates in the order of the file, not of the process

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
