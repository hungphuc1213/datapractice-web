## Approach

1. Attach the genre to every rating with a merge.
2. Aggregate twice from the same rating rows: per title and per genre. Both results have a column `avg`.
3. Merging them on `genre` would create `avg_x`/`avg_y`; `suffixes=("_title", "_genre")` gives meaningful names instead.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(ratings, titles):
    r = ratings.merge(titles, on="title_id", how="inner")
    t = r.groupby(["title_id", "title_name", "genre"], as_index=False).agg(avg=("rating", "mean"))
    g = r.groupby("genre", as_index=False).agg(avg=("rating", "mean"))
    out = t.merge(g, on="genre", suffixes=("_title", "_genre"))
    out["diff"] = (out["avg_title"] - out["avg_genre"]).round(2)
    out["avg_title"] = out["avg_title"].round(2)
    out["avg_genre"] = out["avg_genre"].round(2)
    return out.sort_values(["diff", "title_id"], ascending=[False, True])[["title_id", "title_name", "genre", "avg_title", "avg_genre", "diff"]]
```

## Common mistakes

- Genre average = mean of title averages → titles with few ratings weigh as much as popular ones
- Rounds diff to 1 decimal instead of 2

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
