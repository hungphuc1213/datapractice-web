## Approach

1. `str.extract(r"(\d+)\s*units?")` returns the digits captured by the parentheses, NaN when the pattern is absent (`s?` makes the plural optional).
2. Convert to a number, fill the missing ones with 1 and cast to `int`.
3. `str.contains("urgent", case=False)` ignores letter case.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(bookings):
    out = bookings[["booking_id", "service_type"]].copy()
    out["units"] = bookings["service_type"].str.extract(r"(\d+)\s*units?", expand=False).astype(float).fillna(1).astype(int)
    out["is_urgent"] = bookings["service_type"].str.contains("urgent", case=False)
    return out
```

## Common mistakes

- Missing units become 0 instead of 1
- Case-sensitive search → 'URGENT' is missed

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
