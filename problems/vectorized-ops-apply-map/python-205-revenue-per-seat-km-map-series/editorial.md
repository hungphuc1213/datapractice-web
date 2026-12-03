## Approach

1. `routes.set_index("route_code")["distance_km"]` is a Series that works like a lookup table.
2. `flights["route_code"].map(that_series)` returns each flight's distance, aligned with the flights rows.
3. Then compute RASK with vectorized arithmetic and round.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(flights, routes):
    dist = routes.set_index("route_code")["distance_km"]
    out = flights[["flight_id", "route_code"]].copy()
    out["distance_km"] = flights["route_code"].map(dist)
    out["rask_cents"] = (flights["revenue_usd"] * 100 / (flights["seats"] * out["distance_km"])).round(2)
    return out
```

## Common mistakes

- Divides by passengers instead of seats (that is yield, not RASK)
- Forgets * 100 → dollars, mostly 0.0 after rounding

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
