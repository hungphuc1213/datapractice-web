## Approach

1. String methods live under `.str`: `menu_items["item_name"].str.lower()` lower-cases every name.
2. `.str.contains("latte")` gives a boolean Series; `~` negates a mask (not).
3. Filter with the mask but return the original `item_name` values.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(menu_items):
    name = menu_items["item_name"].str.lower()
    m = name.str.contains("latte") & ~name.str.contains("decaf")
    return menu_items.loc[m, ["item_id", "item_name", "category", "price"]]
```

## Common mistakes

- Case-sensitive contains → 'LATTE' and 'latte' are missed
- Forgets to exclude decaf drinks
- Returns the lower-cased names instead of the stored names

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
