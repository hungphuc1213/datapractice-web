## Approach

1. `margins=True` appends a row and a column with the totals of the same `aggfunc`.
2. `margins_name` sets their label.
3. Cast to int, clear the columns name and reset the index.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(class_attendance):
    out = class_attendance.pivot_table(index="gym", columns="class_type", values="visits", aggfunc="sum",
                                       fill_value=0, margins=True, margins_name="Total").astype(int)
    out.columns.name = None
    return out.reset_index()
```

## Common mistakes

- Adds only the Total column, no Total row
- Default margins_name 'All' instead of 'Total'

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
