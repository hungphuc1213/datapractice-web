## Approach

1. `validate="many_to_one"` makes pandas raise an error if `users` ever had a duplicated `user_id`; it is a cheap safety check on joins.
2. After the merge each session carries its user's plan and country.
3. Group by both keys, count distinct users with `nunique`, then divide.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(watch_sessions, users):
    m = watch_sessions.merge(users, on="user_id", how="inner", validate="many_to_one")
    out = m.groupby(["plan", "country"], as_index=False).agg(viewers=("user_id", "nunique"), minutes=("minutes_watched", "sum"))
    out["minutes_per_viewer"] = (out["minutes"] / out["viewers"]).round(1)
    return out.sort_values(["plan", "country"])
```

## Common mistakes

- Counts sessions instead of distinct viewers → minutes per session, not per viewer
- Divides by every subscriber of the segment, including those who never watched

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
