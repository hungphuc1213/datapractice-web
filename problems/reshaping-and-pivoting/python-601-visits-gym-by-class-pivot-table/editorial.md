## Approach

1. `pivot_table` groups and spreads in one call: `index` gives the rows, `columns` the new columns, `values` + `aggfunc` fill the cells.
2. `fill_value=0` replaces empty combinations.
3. `reset_index()` turns `gym` back into a column; clearing `columns.name` removes the leftover `class_type` header label.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(class_attendance):
    out = class_attendance.pivot_table(index="gym", columns="class_type", values="visits", aggfunc="sum", fill_value=0)
    out.columns.name = None
    return out.reset_index()
```

## Common mistakes

- aggfunc='count' → counts weekly rows instead of summing visits
- Default aggfunc is mean → average visits per row, not totals
- No fill_value → empty cells are NaN instead of 0

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
