## Approach

1. `unstack(level)` moves an index level into columns (long → wide); `stack()` does the reverse (wide → long).
2. On the wide table `idxmax(axis=1)` returns the column label of each row's maximum, `max(axis=1)` the value.
3. After `stack()`, keep values > 0 and count per class with `groupby(level="class_type").size()`.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(class_attendance):
    s = class_attendance.groupby(["class_type", "week_start"])["visits"].sum()
    wide = s.unstack("week_start", fill_value=0)
    long = wide.stack()
    out = pd.DataFrame({
        "best_week": wide.idxmax(axis=1).dt.strftime("%Y-%m-%d"),
        "best_visits": wide.max(axis=1),
        "weeks_active": long[long > 0].groupby(level="class_type").size(),
    })
    return out.reset_index().sort_values("class_type")
```

## Common mistakes

- Reports the latest week instead of the week with the most visits
- weeks_active = number of columns → counts weeks with 0 visits too

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
