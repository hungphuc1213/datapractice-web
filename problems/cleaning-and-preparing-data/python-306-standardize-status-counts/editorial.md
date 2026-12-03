## Approach

1. Normalize with `str.strip().str.lower()` so that `'done '` and `'Done'` become the same key.
2. `map` + `fillna("other")` turns every key into one of four labels.
3. `value_counts()` counts each label; `rename_axis(...).reset_index(name=...)` turns the result into two named columns. Sort as required.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(bookings):
    key = bookings["status"].str.strip().str.lower()
    mapping = {"completed": "completed", "complete": "completed", "done": "completed",
               "cancelled": "cancelled", "canceled": "cancelled", "cancel": "cancelled",
               "pending": "pending", "new": "pending"}
    clean = key.map(mapping).fillna("other")
    out = clean.value_counts().rename_axis("status_clean").reset_index(name="bookings")
    return out.sort_values(["bookings", "status_clean"], ascending=[False, True])
```

## Common mistakes

- Forgets strip() → 'done ' and 'Pending ' go to other
- No fillna('other') → unmapped statuses disappear from the counts

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
