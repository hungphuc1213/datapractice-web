## Approach

1. Select several columns with a **list** inside the brackets: `menu_items[["item_name", "category", "price"]]` (double brackets = a DataFrame).
2. Rename with `rename(columns={old: new})`; it returns a new DataFrame.
3. The order of the list decides the order of the output columns.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(menu_items):
    result = menu_items[["item_name", "category", "price"]]
    return result.rename(columns={"item_name": "name", "category": "section", "price": "price_usd"})
```

## Common mistakes

- Selects the right columns but forgets to rename them
- Columns in the wrong order
- Returns every column instead of the three requested

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
