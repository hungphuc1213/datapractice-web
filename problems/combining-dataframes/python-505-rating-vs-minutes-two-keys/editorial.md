## Approach

1. Aggregate sessions to one row per (user, title) **before** merging, otherwise each rating is repeated once per session.
2. `on=["user_id", "title_id"]` matches on both columns at once.
3. Fill missing minutes with 0 and cast to int.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(watch_sessions, ratings):
    watched = watch_sessions.groupby(["user_id", "title_id"], as_index=False)["minutes_watched"].sum()
    out = ratings.merge(watched, on=["user_id", "title_id"], how="left")
    out["minutes"] = out["minutes_watched"].fillna(0).astype(int)
    return out[["user_id", "title_id", "rating", "minutes"]]
```

## Common mistakes

- Merges on title_id only → every rating gets the title's minutes from all users
- Merges raw sessions → one rating row per session (duplicated ratings)

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
