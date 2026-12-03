## Approach

1. `pd.crosstab(a, b)` counts combinations; with `values=` and `aggfunc="sum"` it sums a column instead.
2. `normalize="index"` divides each row by its total, `"columns"` each column, `"all"` the grand total.
3. Multiply by 100, round and reset the index.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(class_attendance):
    ct = pd.crosstab(class_attendance["gym"], class_attendance["class_type"], values=class_attendance["visits"],
                     aggfunc="sum", normalize="index").fillna(0)
    ct = (ct * 100).round(1)
    ct.columns.name = None
    return ct.reset_index().sort_values("gym")
```

## Common mistakes

- normalize='columns' → share of each class's visits by gym (columns sum to 100)
- No values/aggfunc → shares of rows, not of visits

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
