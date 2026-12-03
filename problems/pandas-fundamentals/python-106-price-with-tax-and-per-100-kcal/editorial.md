## Approach

1. Work on a copy (`.copy()`) of the columns you keep, then add new columns with `out["new"] = ...`.
2. Arithmetic on a whole column is vectorized: `menu_items["price"] * 1.08` computes every row at once; `.round(2)` rounds.
3. Replace 0 calories by NaN before dividing: `calories.where(calories > 0)` keeps values where the condition is True and puts NaN elsewhere. NaN in a division gives NaN.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(menu_items):
    out = menu_items[["item_id", "item_name", "price"]].copy()
    out["price_with_tax"] = (menu_items["price"] * 1.08).round(2)
    kcal = menu_items["calories"].where(menu_items["calories"] > 0)
    out["price_per_100kcal"] = (menu_items["price"] / kcal * 100).round(2)
    return out
```

## Common mistakes

- Divides by 0 calories → inf instead of NaN
- Forgets to round to 2 decimals
- Adds 0.08 instead of multiplying by 1.08

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
