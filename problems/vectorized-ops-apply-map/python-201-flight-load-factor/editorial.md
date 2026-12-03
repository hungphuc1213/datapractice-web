## Approach

1. Columns support arithmetic directly: `flights["passengers"] / flights["seats"]` divides row by row, no loop needed.
2. Multiply by 100 and round with `.round(1)`.
3. Add the new column to a copy of the selected columns.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(flights):
    out = flights[["flight_id", "route_code", "passengers", "seats"]].copy()
    out["load_factor_pct"] = (flights["passengers"] / flights["seats"] * 100).round(1)
    return out
```

## Common mistakes

- Forgets * 100 → a ratio instead of a percentage
- Uses // → the percentage is truncated to a whole number
- Divides seats by passengers (inverted ratio)

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
