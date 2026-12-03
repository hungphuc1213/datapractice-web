## Approach

1. Build both sources as Series indexed by `user_id`.
2. For the fallback: attach genres, sort by user, rating (descending) and title_id, then `drop_duplicates("user_id")` keeps each user's top row.
3. `a.combine_first(b)` keeps `a` and fills its missing values from `b` (aligned on the index); then `reindex` back to the users' order.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(users, ratings, titles):
    crm = pd.Series(np.where(users["user_id"] % 2 == 0, "Drama", None), index=users["user_id"])
    r = ratings.merge(titles[["title_id", "genre"]], on="title_id").sort_values(["user_id", "rating", "title_id"], ascending=[True, False, True])
    fallback = r.drop_duplicates("user_id").set_index("user_id")["genre"]
    fav = crm.combine_first(fallback).reindex(users["user_id"])
    return pd.DataFrame({"user_id": users["user_id"].values, "favourite_genre": fav.values})
```

## Common mistakes

- fallback.combine_first(crm) → the rating genre overrides the CRM value
- Sorts ratings ascending → picks the lowest-rated title

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
