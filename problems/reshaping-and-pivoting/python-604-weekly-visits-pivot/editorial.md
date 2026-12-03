## Approach

1. `pivot` only reshapes: it raises an error if an (index, column) pair appears twice, so aggregate with `groupby` first.
2. Fill missing cells with 0 and cast to int.
3. Format the week and move it to the first column (`insert(0, ...)` with `pop`).

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(class_attendance):
    weekly = class_attendance.groupby(["week_start", "class_type"], as_index=False)["visits"].sum()
    wide = weekly.pivot(index="week_start", columns="class_type", values="visits").fillna(0).astype(int)
    wide.columns.name = None
    wide = wide.reset_index()
    wide.insert(0, "week", wide.pop("week_start").dt.strftime("%Y-%m-%d"))
    return wide.sort_values("week")
```

## Common mistakes

- No fillna(0) → weeks without a class stay NaN
- Counts members instead of summing visits

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
