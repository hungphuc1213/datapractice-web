## Approach

1. Filter the regular items first and work on a `.copy()` so you can add a column safely.
2. Create `reason` empty, then fill it with `.loc[mask, "reason"] = "..."` once per rule (comparisons with NaN are False, so `calories > 400` never flags unknown calories).
3. Keep rows where `reason` is filled (`notna()`), then sort with three keys and two directions.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(menu_items):
    regular = menu_items[menu_items["is_seasonal"] == False].copy()
    regular["reason"] = None
    regular.loc[regular["calories"] > 400, "reason"] = "High calories"
    unknown = regular["calories"].isna() & (regular["category"] == "Bakery")
    regular.loc[unknown, "reason"] = "Unknown calories"
    out = regular[regular["reason"].notna()]
    out = out.sort_values(["reason", "price", "item_id"], ascending=[True, False, True])
    return out[["item_id", "item_name", "category", "calories", "reason"]]
```

## Common mistakes

- Forgets to exclude seasonal items
- calories >= 400 → items at exactly 400 are flagged
- Flags unknown calories in every category, not only Bakery

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
