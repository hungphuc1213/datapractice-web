## Approach

1. Filter operated flights, then `map` the region from a Series indexed by `route_code`.
2. Write the three conditions as boolean Series in priority order and give them to `np.select` with `default=""`.
3. Keep rows with a non-empty flag and sort by `flag`, then `flight_id`.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(flights, routes):
    op = flights[flights["passengers"] > 0].copy()
    op["region"] = op["route_code"].map(routes.set_index("route_code")["region"])
    lf = op["passengers"] / op["seats"] * 100
    conditions = [op["delay_min"] > 120,
                  (op["region"] == "International") & (lf < 60),
                  (op["region"] == "Domestic") & (lf < 50)]
    op["flag"] = np.select(conditions, ["Long delay", "Empty international", "Empty domestic"], default="")
    op["load_factor_pct"] = lf.round(1)
    out = op[op["flag"] != ""].sort_values(["flag", "flight_id"])
    return out[["flight_id", "route_code", "region", "load_factor_pct", "delay_min", "flag"]]
```

## Common mistakes

- Checks the load rules before the delay rule → a long-delayed empty flight gets the wrong flag
- Uses the 60% threshold for domestic flights too

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
