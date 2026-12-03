## Approach

1. Missing numbers are `NaN` in pandas. `NaN == NaN` is False, so never compare with `== np.nan`.
2. `Series.isna()` returns True exactly for missing values.
3. Use it as the row mask in `.loc`.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(menu_items):
    return menu_items.loc[menu_items["calories"].isna(), ["item_id", "item_name", "category"]]
```

## Common mistakes

- Compares with == np.nan → always False, no rows
- Treats 0 calories as missing
- Uses notna() → returns the measured items instead

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
