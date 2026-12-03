## Approach

1. De-duplicate the watched user ids so the merge cannot multiply users.
2. `indicator=True` adds a `_merge` column: `'both'`, `'left_only'` or `'right_only'`.
3. `'left_only'` rows are users without a match: that is the anti-join. (`users[~users["user_id"].isin(...)]` is an equivalent shortcut.)

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(users, watch_sessions):
    watched = watch_sessions[["user_id"]].drop_duplicates()
    m = users.merge(watched, on="user_id", how="left", indicator=True)
    return m.loc[m["_merge"] == "left_only", ["user_id", "country", "plan"]]
```

## Common mistakes

- Inner merge → returns users who DID watch
- Keeps _merge == 'both' → the opposite set

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
