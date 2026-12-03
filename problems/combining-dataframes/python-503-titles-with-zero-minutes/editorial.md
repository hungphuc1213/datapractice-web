## Approach

1. Aggregate the sessions per title first, then left-merge the result onto `titles` so every title stays.
2. Titles without sessions get NaN; `fillna(0)` and `astype(int)` (NaN forces floats).
3. Sort descending by minutes, ascending by id.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(titles, watch_sessions):
    agg = watch_sessions.groupby("title_id", as_index=False).agg(sessions=("session_id", "count"), total_minutes=("minutes_watched", "sum"))
    out = titles[["title_id", "title_name"]].merge(agg, on="title_id", how="left")
    out[["sessions", "total_minutes"]] = out[["sessions", "total_minutes"]].fillna(0).astype(int)
    return out.sort_values(["total_minutes", "title_id"], ascending=[False, True])
```

## Common mistakes

- Inner merge → titles nobody watched disappear
- Counts rows after a left merge with size → unwatched titles get 1 session

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
