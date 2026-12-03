## Approach

1. `DataFrame.nlargest(n, column)` returns the n rows with the largest values.
2. By default only n rows are returned; `keep='all'` also keeps every row tied with the last place.
3. Select the three output columns.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(menu_items):
    return menu_items.nlargest(3, "price", keep="all")[["item_id", "item_name", "price"]]
```

## Common mistakes

- sort_values + head(3) → tied items are cut off
- Uses nsmallest → the cheapest items
- nlargest without keep='all' → only 3 rows even when there are ties

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
