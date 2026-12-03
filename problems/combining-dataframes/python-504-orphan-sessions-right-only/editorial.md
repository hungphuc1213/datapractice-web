## Approach

1. Put `titles` on the left and `watch_sessions` on the right with `how="right"` (or swap tables and use left).
2. With `indicator=True`, sessions without a matching title are `'right_only'`.
3. Select the session columns.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(watch_sessions, titles):
    m = titles[["title_id"]].merge(watch_sessions, on="title_id", how="right", indicator=True)
    return m.loc[m["_merge"] == "right_only", ["session_id", "title_id", "minutes_watched"]]
```

## Common mistakes

- Keeps left_only → titles without sessions instead of sessions without titles
- Looks for missing names after an inner merge → orphans were already dropped

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
