## Approach

1. `sort_values` accepts a list of columns and a list of directions: `ascending=[True, False, True]`.
2. The tie-breaker `item_id` makes the order unique when two items share a price.
3. Select the output columns after sorting (the row order is kept).

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(menu_items):
    out = menu_items.sort_values(["category", "price", "item_id"], ascending=[True, False, True])
    return out[["item_id", "category", "item_name", "price"]]
```

## Common mistakes

- Sorts price ascending (cheapest first)
- Breaks price ties by item_id descending
- Sorts by price only, ignoring the section

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
