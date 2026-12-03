## Approach

1. `Series.median()` skips NaN by default.
2. `fillna(value)` replaces missing values with that value.
3. Compute the flag from the **original** column with `isna()`; after filling there is nothing missing anymore.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(bookings):
    out = bookings[["booking_id"]].copy()
    median = bookings["technician_rating"].median()
    out["rating_filled"] = bookings["technician_rating"].fillna(median)
    out["was_missing"] = bookings["technician_rating"].isna()
    return out
```

## Common mistakes

- Fills with the mean instead of the median
- Fills with 0 → drags every average down
- Computes the flag after filling → always False

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
