## Approach

1. Write a small function that receives one row (a Series) and returns the message.
2. `flights.apply(f, axis=1)` calls it once per row; use it when the logic mixes several columns and text formatting.
3. The delay column holds floats (it has NaN), so convert with `int(...)` before formatting.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(flights):
    def message(row):
        if pd.isna(row["delay_min"]):
            return "Cancelled"
        if row["delay_min"] > 0:
            return f"Delayed {int(row['delay_min'])} min"
        return f"On time - {int(row['passengers'])} passengers"

    out = flights[["flight_id"]].copy()
    out["message"] = flights.apply(message, axis=1)
    return out
```

## Common mistakes

- Formats the float delay → 'Delayed 25.0 min'
- Uses >= 0 → flights that arrive exactly on time show 'Delayed 0 min'

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
