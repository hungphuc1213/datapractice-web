## Approach

1. Aggregate each fact table to **one row per user** first; merging two raw one-to-many tables multiplies rows (each session × each rating).
2. Left-merge both summaries onto `users` so everyone stays; fill counts with 0 and keep `avg_rating` missing.
3. Assign segments with `np.select` in priority order and sort.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(users, watch_sessions, ratings):
    w = watch_sessions.groupby("user_id", as_index=False).agg(sessions=("session_id", "count"), minutes=("minutes_watched", "sum"))
    r = ratings.groupby("user_id", as_index=False).agg(ratings_given=("rating", "count"), avg_rating=("rating", "mean"))
    out = users[["user_id", "plan"]].merge(w, on="user_id", how="left").merge(r, on="user_id", how="left")
    for c in ["sessions", "minutes", "ratings_given"]:
        out[c] = out[c].fillna(0).astype(int)
    out["avg_rating"] = out["avg_rating"].round(2)
    out["segment"] = np.select([out["sessions"] == 0, out["ratings_given"] >= 3, out["minutes"] >= 300],
                               ["Inactive", "Critic", "Binger"], default="Casual")
    return out.sort_values("user_id")[["user_id", "plan", "sessions", "minutes", "ratings_given", "avg_rating", "segment"]]
```

## Common mistakes

- Merges the raw sessions and ratings before aggregating → many-to-many rows inflate every count
- Inner merge with sessions → inactive users disappear

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
