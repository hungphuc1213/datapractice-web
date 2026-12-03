## Approach

1. Build one boolean Series per condition: `menu_items["category"] == "Espresso"` and `menu_items["price"] < 4.50`.
2. Combine them with `&` (and). Each condition needs its own **parentheses** because `&` binds tighter than `==`.
3. Use `.loc[mask, columns]` to filter rows and pick columns in one step.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(menu_items):
    mask = (menu_items["category"] == "Espresso") & (menu_items["price"] < 4.50)
    return menu_items.loc[mask, ["item_id", "item_name", "size", "price"]]
```

## Common mistakes

- Uses | instead of & → cheap items of every category slip in
- Uses <= 4.50 → items at exactly 4.50 are included
- Forgets the category condition

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
