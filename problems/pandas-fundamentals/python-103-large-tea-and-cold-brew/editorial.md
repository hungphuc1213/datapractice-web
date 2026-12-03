## Approach

1. `Series.isin([...])` is True when the value is one of the listed values: cleaner than several `==` joined with `|`.
2. Combine it with the size condition using `&` (in parentheses).
3. Filter and select the four columns with `.loc`.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(menu_items):
    mask = menu_items["category"].isin(["Tea", "Cold Brew"]) & (menu_items["size"] == "Large")
    return menu_items.loc[mask, ["item_id", "item_name", "category", "price"]]
```

## Common mistakes

- Keeps only Tea, forgets Cold Brew
- Forgets the size filter

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
