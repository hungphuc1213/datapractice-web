## Approach

1. `np.where(condition, a, b)` picks `a` where the condition is True and `b` elsewhere, for the whole column at once.
2. Comparisons with NaN are False, so `delay_min <= 15` would send cancelled flights to `'Delayed'`: test `isna()` **first**.
3. Nest a second `np.where` for the remaining two cases.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(flights):
    out = flights[["flight_id", "delay_min"]].copy()
    out["status"] = np.where(flights["delay_min"].isna(), "Cancelled",
                             np.where(flights["delay_min"] <= 15, "On time", "Delayed"))
    return out
```

## Common mistakes

- No NaN check → cancelled flights are labelled Delayed
- Uses < 15 → a 15-minute delay is labelled Delayed

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
