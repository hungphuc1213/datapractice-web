## Approach

1. `groupby("event_name")["user_id"].nunique()` counts distinct users per event.
2. `reindex(steps)` puts the steps in funnel order (groupby sorts alphabetically).
3. Divide by the first value for `pct_of_first` and by `shift(1)` for `pct_of_prev`.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(events):
    steps = ["view_product", "add_to_cart", "begin_checkout", "purchase"]
    users = events.groupby("event_name")["user_id"].nunique().reindex(steps, fill_value=0)
    out = pd.DataFrame({"step": steps, "users": users.values})
    out["pct_of_first"] = (out["users"] / out["users"].iloc[0] * 100).round(1)
    out["pct_of_prev"] = (out["users"] / out["users"].shift(1) * 100).round(1)
    return out
```

## Common mistakes

- Counts events instead of distinct users
- Keeps the alphabetical order of groupby instead of the funnel order

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
